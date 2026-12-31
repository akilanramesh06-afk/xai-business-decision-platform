
import numpy as np
import pandas as pd
import pytest
import shap
from pathlib import Path
from sklearn.linear_model import LinearRegression
from src.validate import rolling_origin_validate

from src.forecast import make_feature_rows

from src.data import load_data
from src.features import build_monthly_panel, add_features
from src.forecast import load_artifacts, forecast_next_month
from src.recommendations import build_forecast_metrics
pytestmark = pytest.mark.requires_data
from sklearn.linear_model import LinearRegression

from src.data import load_data
from src.features import (
    build_monthly_panel,
    add_features,
    time_split,
    build_training_matrix,
)
from src.evaluate import evaluate


@pytest.fixture(scope="module")
def forecast_results():
    df = load_data()

    panel = add_features(build_monthly_panel(df))
    model, features = load_artifacts()

    series, total = forecast_next_month(
        panel=panel,
        model=model,
        features=features
    )

    return df, panel, series, total


def test_generates_12_series(forecast_results):
    _, _, series, _ = forecast_results

    assert len(series) == 12
    assert series[["Region", "Category"]].drop_duplicates().shape[0] == 12


def test_series_forecasts_sum_to_total(forecast_results):
    _, _, series, total = forecast_results

    assert series["forecast"].sum() == pytest.approx(
        total["forecast"], abs=0.01
    )


def test_january_2018_total_matches_baseline(forecast_results):
    _, _, _, total = forecast_results

    assert pd.Timestamp(total["forecast_month"]) == pd.Timestamp("2018-01-01")

    assert total["forecast"] == pytest.approx(
        40455.462180736016, abs=0.01
    )


def test_recommendation_forecast_matches_shared_forecast(
    forecast_results
):
    df, _, _, total = forecast_results

    recommendation = build_forecast_metrics(df)

    assert recommendation.iloc[0]["forecast_sales"] == pytest.approx(
        total["forecast"], abs=0.01
    )

    assert pd.Timestamp(
        recommendation.iloc[0]["forecast_month"]
    ) == pd.Timestamp(total["forecast_month"])


def test_forecasts_are_finite_and_non_negative(forecast_results):
    _, _, series, total = forecast_results

    assert np.isfinite(series["forecast"]).all()
    assert (series["forecast"] >= 0).all()
    assert np.isfinite(total["forecast"])
    assert total["forecast"] >= 0

def test_shap_additivity_for_all_12_series(forecast_results):
    _, panel, series, total = forecast_results

    model, features = load_artifacts()

    historical = panel.copy()

    base_features = ["t", "prev_month_sales"]
    categorical_features = ["Region", "Category", "Month"]

    dummy_data = pd.get_dummies(
        historical[categorical_features].astype(str),
        drop_first=True,
        dtype=int
    )

    background = pd.concat(
        [
            historical[base_features].reset_index(drop=True),
            dummy_data.reset_index(drop=True)
        ],
        axis=1
    )

    background = background.loc[
        historical["prev_month_sales"].notna().to_numpy()
    ].reindex(columns=features, fill_value=0)

    explainer = shap.LinearExplainer(model, background)

    forecast_month = pd.Timestamp(total["forecast_month"])

    for row in series.itertuples(index=False):
        latest = (
            panel[
                (panel["Region"] == row.Region)
                & (panel["Category"] == row.Category)
            ]
            .sort_values("MonthDate")
            .iloc[-1]
        )

        input_row = pd.DataFrame([{
            "Region": row.Region,
            "Category": row.Category,
            "Month": forecast_month.month,
            "t": (forecast_month.year - 2014) * 12
                 + forecast_month.month - 1,
            "prev_month_sales": float(latest["Sales"])
        }])

        X = make_feature_rows(input_row, features)

        explanation = explainer(X)

        reconstructed = (
            float(np.asarray(explanation.base_values).reshape(-1)[0])
            + float(np.asarray(explanation.values).sum())
        )

        raw_prediction = float(model.predict(X)[0])

        assert reconstructed == pytest.approx(
            raw_prediction, abs=1e-6
        )


def test_shared_forecast_matches_day14_full_year_rolling_prediction(
    forecast_results
):
    _, panel, _, _ = forecast_results

    # Reproduce Day 14 notebook feature construction.
    base_features = ["t", "prev_month_sales"]
    categorical_features = ["Region", "Category", "Month"]

    dummy_data = pd.get_dummies(
        panel[categorical_features].astype(str),
        drop_first=True,
        dtype=int
    )

    feature_data = pd.concat(
        [
            panel[base_features].reset_index(drop=True),
            dummy_data.reset_index(drop=True)
        ],
        axis=1
    )

    features = feature_data.columns.tolist()

    notebook_panel = pd.concat(
        [
            panel.reset_index(drop=True),
            dummy_data.reset_index(drop=True)
        ],
        axis=1
    )

    notebook_panel = notebook_panel.dropna(
        subset=features
    ).reset_index(drop=True)

    # Evaluate every month of 2017.
    validation_months = pd.date_range(
        start="2017-01-01",
        end="2017-12-01",
        freq="MS"
    )

    # Original Day 14 rolling-origin predictions.
    day14_predictions = rolling_origin_validate(
        panel=notebook_panel,
        features=features,
        make_model=LinearRegression,
        months=validation_months
    )

    shared_results = []

    for month in validation_months:

        # Train using observations strictly before this month.
        train = notebook_panel[
            notebook_panel["MonthDate"] < month
        ]

        model = LinearRegression()
        model.fit(train[features], train["Sales"])

        # Use the shared serving forecast pipeline.
        inference_panel = panel[
            panel["MonthDate"] < month
        ].copy()

        shared_series, shared_total = forecast_next_month(
            panel=inference_panel,
            model=model,
            features=features
        )

        assert pd.Timestamp(
            shared_total["forecast_month"]
        ) == month

        month_results = shared_series[
            ["Region", "Category", "forecast"]
        ].copy()

        month_results["MonthDate"] = month

        shared_results.append(month_results)

    shared_predictions = pd.concat(
        shared_results,
        ignore_index=True
    )

    # Compare Day 14 and shared serving predictions.
    comparison = day14_predictions.merge(
        shared_predictions,
        on=["MonthDate", "Region", "Category"],
        how="inner"
    )

    assert len(comparison) == 144

    np.testing.assert_allclose(
        comparison["Predicted_Sales"].to_numpy(),
        comparison["forecast"].to_numpy(),
        rtol=0,
        atol=1e-6
    )

    # Verify full-year rolling-origin MAE.
    rolling_mae = np.mean(
        np.abs(
            comparison["Sales"].to_numpy()
            - comparison["forecast"].to_numpy()
        )
    )

    assert rolling_mae == pytest.approx(
        2301.7568,
        abs=0.02
    )

def test_historical_backtest_2017():
    # Build historical monthly data.
    df = load_data()
    panel = build_monthly_panel(df)
    panel = add_features(panel)

    # Train only on data before January 2017.
    train, test = time_split(panel, "2017-01-01")

    assert train["MonthDate"].max() < test["MonthDate"].min()

    # Build training and testing matrices.
    X_train, y_train = build_training_matrix(train)
    X_test, y_test = build_training_matrix(test)

    # Ensure both matrices have identical feature columns.
    X_test = X_test.reindex(
        columns=X_train.columns,
        fill_value=0
    )

    # Fit a fresh model using training data only.
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predict the unseen historical period.
    predictions = model.predict(X_test)

    # Evaluate model performance.
    metrics = evaluate(y_test, predictions)
    print("\n2017 Historical Backtest Metrics:")
    for name, value in metrics.items():
        print(f"{name}: {value:.4f}")

    assert len(test) == 144
    assert len(predictions) == len(y_test)
    assert all(
        np.isfinite(value)
        for value in metrics.values()
        if not np.isnan(value)
    )
    assert metrics["MAE"] >= 0
    assert metrics["RMSE"] >= metrics["MAE"]
    assert metrics["WAPE"] >= 0