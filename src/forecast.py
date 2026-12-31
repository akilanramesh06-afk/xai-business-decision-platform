
"""Shared forecasting pipeline for the XAI Business Decision Platform."""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from src.time_index import calculate_time_index
from src.errors import ModelError


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MODEL_DIR = PROJECT_ROOT / "models"

KNOWN_REGIONS = {"Central", "East", "South", "West"}
KNOWN_CATEGORIES = {"Furniture", "Office Supplies", "Technology"}


def load_artifacts(model_dir=DEFAULT_MODEL_DIR):
    """Load the trained model and its ordered feature list."""

    model_dir = Path(model_dir)
    model_path = model_dir / "sales_model.joblib"
    features_path = model_dir / "features.json"

    if not model_path.is_file():
        raise ModelError(
            f"Model not found: {model_path}. "
            "Run the model training script first."
        )

    if not features_path.is_file():
        raise ModelError(
            f"Feature file not found: {features_path}. "
            "Regenerate the model artifacts."
        )

    try:
        model = joblib.load(model_path)

        with features_path.open("r", encoding="utf-8") as file:
            features = json.load(file)

    except Exception as exc:
        raise ModelError(
            f"Could not load model artifacts: {exc}"
        ) from exc

    if not isinstance(features, list) or not features:
        raise ModelError(
            "features.json must contain a non-empty list."
        )

    if len(features) != len(set(features)):
        raise ModelError(
            "Duplicate feature names found in features.json."
        )

    if hasattr(model, "n_features_in_"):
        if model.n_features_in_ != len(features):
            raise ModelError(
                "Model feature count does not match features.json."
            )

    return model, features


def make_feature_rows(rows, features):
    """
    Convert forecast input rows into the exact training feature matrix.

    Required input columns:
    Region, Category, Month, t, prev_month_sales.
    """

    required = {
        "Region", "Category", "Month", "t", "prev_month_sales"
    }

    missing = required.difference(rows.columns)
    if missing:
        raise ValueError(f"Missing forecast columns: {sorted(missing)}")

    if rows.empty:
        raise ValueError("Forecast rows cannot be empty.")

    result = rows.copy()

    if not result["Region"].isin(KNOWN_REGIONS).all():
        raise ValueError("Unknown region found in forecast rows.")

    if not result["Category"].isin(KNOWN_CATEGORIES).all():
        raise ValueError("Unknown category found in forecast rows.")

    result["Month"] = pd.to_numeric(result["Month"], errors="raise")
    if not result["Month"].between(1, 12).all():
        raise ValueError("Month must be an integer between 1 and 12.")

    if not np.equal(result["Month"], result["Month"].astype(int)).all():
        raise ValueError("Month must contain integers.")

    result["Month"] = result["Month"].astype(int)

    for column in ["t", "prev_month_sales"]:
        result[column] = pd.to_numeric(result[column], errors="raise")

        if not np.isfinite(result[column]).all():
            raise ValueError(f"{column} must contain finite values.")

    if (result["prev_month_sales"] < 0).any():
        raise ValueError("Previous-month sales cannot be negative.")

    # Preserve the complete training categories during inference.
# Otherwise, a single-month forecast can incorrectly drop that month.
    categorical_data = result[["Region", "Category", "Month"]].copy()

    categorical_data["Region"] = pd.Categorical(
        categorical_data["Region"],
        categories=["Central", "East", "South", "West"]
    )

    categorical_data["Category"] = pd.Categorical(
        categorical_data["Category"],
        categories=["Furniture", "Office Supplies", "Technology"]
    )

    categorical_data["Month"] = pd.Categorical(
        categorical_data["Month"],
        categories=list(range(1, 13))
    )

    X = pd.concat(
        [
            result[["t", "prev_month_sales"]].reset_index(drop=True),
            pd.get_dummies(
                categorical_data,
                columns=["Region", "Category", "Month"],
                drop_first=True,
                dtype=int
            ).reset_index(drop=True)
        ],
        axis=1
    )

    X = X.reindex(columns=features, fill_value=0)

    if list(X.columns) != list(features):
        raise ValueError("Feature matrix columns do not match saved feature order.")

    if not np.isfinite(X.to_numpy(dtype=float)).all():
        raise ValueError("Feature matrix contains non-finite values.")

    return X


def forecast_next_month(
    panel,
    model,
    features,
    prev_sales_override=None,
):
    """
    Forecast all 12 Region × Category series for the month after the panel ends.

    prev_sales_override:
        Optional dictionary mapping (Region, Category) to a replacement
        previous-month sales value. This allows a what-if for one series.

    Returns:
        series_forecasts: 12-row DataFrame containing raw and clipped forecasts.
        total_forecast: dictionary containing forecast month, raw total and
                        clipped total.
    """

    required = {"MonthDate", "Region", "Category", "Sales"}
    missing = required.difference(panel.columns)

    if missing:
        raise ValueError(f"Panel is missing columns: {sorted(missing)}")

    if panel.empty:
        raise ValueError("Monthly panel cannot be empty.")

    data = panel.copy()
    data["MonthDate"] = pd.to_datetime(data["MonthDate"], errors="raise")
    data["Sales"] = pd.to_numeric(data["Sales"], errors="raise")

    if not np.isfinite(data["Sales"]).all() or (data["Sales"] < 0).any():
        raise ValueError("Panel sales must be finite and non-negative.")

    if not data["Region"].isin(KNOWN_REGIONS).all():
        raise ValueError("Panel contains an unknown region.")

    if not data["Category"].isin(KNOWN_CATEGORIES).all():
        raise ValueError("Panel contains an unknown category.")

    latest_month = data["MonthDate"].max().to_period("M").to_timestamp()
    forecast_month = latest_month + pd.offsets.MonthBegin(1)

    latest = (
        data.sort_values("MonthDate")
        .groupby(["Region", "Category"], as_index=False)
        .tail(1)
        .copy()
    )

    expected_series = len(KNOWN_REGIONS) * len(KNOWN_CATEGORIES)

    if len(latest) != expected_series:
        raise ValueError(
            f"Expected {expected_series} Region x Category series, "
            f"found {len(latest)}."
        )

    rows = latest[["Region", "Category", "Sales"]].rename(
        columns={"Sales": "prev_month_sales"}
    )

    rows["Month"] = int(forecast_month.month)
    rows["t"] = calculate_time_index(
    pd.Series([forecast_month])
    ).iloc[0]

    if prev_sales_override is not None:
        if not isinstance(prev_sales_override, dict):
            raise TypeError(
                "prev_sales_override must be a dictionary keyed by "
                "(Region, Category)."
            )

        for key, value in prev_sales_override.items():
            if not isinstance(key, tuple) or len(key) != 2:
                raise ValueError(
                    "Override keys must be (Region, Category) tuples."
                )

            region, category = key

            if region not in KNOWN_REGIONS or category not in KNOWN_CATEGORIES:
                raise ValueError(f"Unknown series in override: {key}")

            value = float(value)

            if not np.isfinite(value) or value < 0:
                raise ValueError(
                    "Override sales must be finite and non-negative."
                )

            mask = (
                rows["Region"].eq(region)
                & rows["Category"].eq(category)
            )

            if not mask.any():
                raise ValueError(f"Series not found: {key}")

            rows.loc[mask, "prev_month_sales"] = value

    X = make_feature_rows(rows, features)

    raw_predictions = np.asarray(model.predict(X), dtype=float)

    if not np.isfinite(raw_predictions).all():
        raise ValueError("Model returned non-finite predictions.")

    result = rows[["Region", "Category"]].copy()
    result.insert(0, "forecast_month", forecast_month)
    result["raw"] = raw_predictions
    result["forecast"] = np.clip(raw_predictions, 0, None)

    total_forecast = {
        "forecast_month": forecast_month,
        "raw": float(result["raw"].sum()),
        "forecast": float(result["forecast"].sum()),
    }

    return result, total_forecast
