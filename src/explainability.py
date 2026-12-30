
from pathlib import Path

import numpy as np
import pandas as pd
import shap

from src.features import build_monthly_panel, add_features
from src.forecast import (
    load_artifacts,
    make_feature_rows,
    forecast_next_month,
)


def build_shap_background(df, model_dir=None):
    """
    Build historical feature data for SHAP explanations.

    Uses the same categorical feature construction as the
    original Day 14 training notebook.
    """
    historical_panel = add_features(
        build_monthly_panel(df)
    )

    base_features = ["t", "prev_month_sales"]
    categorical_features = ["Region", "Category", "Month"]

    dummy_data = pd.get_dummies(
        historical_panel[categorical_features].astype(str),
        drop_first=True,
        dtype=int,
    )

    feature_data = pd.concat(
        [
            historical_panel[base_features].reset_index(drop=True),
            dummy_data.reset_index(drop=True),
        ],
        axis=1,
    )

    valid_mask = historical_panel["prev_month_sales"].notna()
    feature_data = feature_data.loc[valid_mask].copy()

    if model_dir is None:
        _, saved_features = load_artifacts()
    else:
        _, saved_features = load_artifacts(model_dir)
    feature_data = feature_data.reindex(
        columns=saved_features,
        fill_value=0,
    )

    if list(feature_data.columns) != saved_features:
        raise ValueError("SHAP background feature order mismatch.")

    return feature_data.astype(float)


def get_shap_explainer(model, background_X):
    """
    Create a SHAP LinearExplainer for the supplied model
    and historical background data.
    """
    return shap.LinearExplainer(model, background_X)


def calculate_shap_explanation(
    region,
    category,
    panel,
    model,
    features,
    background_X,
    explainer,
):
    """
    Calculate SHAP values for one Region × Category forecast.

    Validates SHAP additivity against the raw model prediction.
    """
    series_forecasts, total = forecast_next_month(
        panel=panel,
        model=model,
        features=features,
    )

    selected = series_forecasts[
        (series_forecasts["Region"] == region)
        & (series_forecasts["Category"] == category)
    ]

    if selected.empty:
        raise ValueError(
            "Selected Region × Category series not found."
        )

    forecast_month = pd.Timestamp(total["forecast_month"])

    latest = (
        panel[
            (panel["Region"] == region)
            & (panel["Category"] == category)
        ]
        .sort_values("MonthDate")
        .iloc[-1]
    )

    rows = pd.DataFrame(
        [
            {
                "Region": region,
                "Category": category,
                "Month": forecast_month.month,
                "t": (
                    (forecast_month.year - 2014) * 12
                    + forecast_month.month - 1
                ),
                "prev_month_sales": float(latest["Sales"]),
            }
        ]
    )

    X = make_feature_rows(rows, features)

    shap_values = explainer(X)

    raw_prediction = float(model.predict(X)[0])

    reconstructed = (
        float(np.asarray(shap_values.base_values).reshape(-1)[0])
        + float(np.asarray(shap_values.values).sum())
    )

    if not np.isclose(raw_prediction, reconstructed, atol=1e-6):
        raise ValueError(
            f"SHAP additivity failed: model={raw_prediction}, "
            f"SHAP reconstruction={reconstructed}"
        )

    return X, shap_values, raw_prediction


def calculate_global_shap_importance(
    background_X,
    model,
    features,
    explainer,
):
    """
    Calculate grouped mean absolute SHAP importance
    across the historical background dataset.
    """
    shap_values = explainer(background_X)
    values = np.asarray(shap_values.values)

    if values.ndim != 2 or values.shape[1] != len(features):
        raise ValueError(
            "Global SHAP feature dimensions do not match."
        )

    feature_importance = np.abs(values).mean(axis=0)

    grouped = {
        "Region": 0.0,
        "Category": 0.0,
        "Month": 0.0,
        "Time Trend": 0.0,
        "Previous Month Sales": 0.0,
    }

    for feature, importance in zip(features, feature_importance):
        if feature.startswith("Region_"):
            group = "Region"
        elif feature.startswith("Category_"):
            group = "Category"
        elif feature.startswith("Month_"):
            group = "Month"
        elif feature == "t":
            group = "Time Trend"
        elif feature == "prev_month_sales":
            group = "Previous Month Sales"
        else:
            raise ValueError(f"Unknown feature: {feature}")

        grouped[group] += float(importance)

    return pd.Series(grouped).sort_values()
