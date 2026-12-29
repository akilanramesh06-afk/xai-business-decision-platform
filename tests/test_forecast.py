
import numpy as np
import pandas as pd
import pytest
import shap
from sklearn.linear_model import LinearRegression
from src.validate import rolling_origin_validate

from src.forecast import make_feature_rows

from src.data import load_data
from src.features import build_monthly_panel, add_features
from src.forecast import load_artifacts, forecast_next_month
from src.recommendations import build_forecast_metrics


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

def test_shared_forecast_matches_day14_rolling_prediction(
    forecast_results
):
    _, panel, _, _ = forecast_results

    selected_month = pd.Timestamp("2017-12-01")

    # Reproduce Day 14 notebook feature construction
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

    # Original Day 14 rolling-origin prediction
    day14_predictions = rolling_origin_validate(
        panel=notebook_panel,
        features=features,
        make_model=LinearRegression,
        months=[selected_month]
    )

    # Train using exactly the same historical observations
    train = notebook_panel[
        notebook_panel["MonthDate"] < selected_month
    ]
    # Compare Day 14 December feature rows with shared feature construction
    valid = notebook_panel[
        notebook_panel["MonthDate"] == selected_month
    ].copy()

    shared_input = valid[
        ["Region", "Category", "Month", "t", "prev_month_sales"]
    ].copy()

    shared_X = make_feature_rows(shared_input, features)
    day14_X = valid[features].reset_index(drop=True)

    print("\nFeature matrix comparison:")
    print("Day 14 shape:", day14_X.shape)
    print("Shared shape:", shared_X.shape)
    print(
        "Maximum feature difference:",
        np.abs(
            day14_X.to_numpy(dtype=float)
            - shared_X.to_numpy(dtype=float)
        ).max()
    )
    print(
        "Different feature columns:",
        [
            col for col in features
            if not np.allclose(
                day14_X[col].to_numpy(dtype=float),
                shared_X[col].to_numpy(dtype=float)
            )
        ]
    )

    model = LinearRegression()
    model.fit(train[features], train["Sales"])

    # Shared forecasting pipeline using only pre-December data
    inference_panel = panel[
        panel["MonthDate"] < selected_month
    ].copy()

    shared_series, shared_total = forecast_next_month(
        panel=inference_panel,
        model=model,
        features=features
    )

    # Compare predictions for every Region × Category
    comparison = day14_predictions.merge(
        shared_series,
        on=["Region", "Category"],
        suffixes=("_day14", "_shared")
    )

    assert len(comparison) == 12

    np.testing.assert_allclose(
        comparison["Predicted_Sales"].to_numpy(),
        comparison["forecast"].to_numpy(),
        rtol=0,
        atol=1e-6
    )

    assert pd.Timestamp(
        shared_total["forecast_month"]
    ) == selected_month
