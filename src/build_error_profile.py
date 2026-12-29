
"""Generate historical residual ranges from Day 14 rolling-origin validation."""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

from src.features import build_monthly_panel, add_features
from src.validate import rolling_origin_validate


ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "clean" / "superstore_clean.csv"
OUTPUT_FILE = ROOT / "models" / "error_profile.json"


def build_profile():
    """Reproduce Day 14 M0 validation and save dollar residual percentiles."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Clean dataset not found: {DATA_FILE}")

    df = pd.read_csv(
        DATA_FILE,
        encoding="utf-8-sig",
        parse_dates=["Order Date"],
    )

    # Reproduce Day 14 panel and feature engineering.
    panel = add_features(build_monthly_panel(df))

    base_features = ["t", "prev_month_sales"]
    categorical_features = ["Region", "Category", "Month"]

    dummy_data = pd.get_dummies(
        panel[categorical_features].astype(str),
        drop_first=True,
        dtype=int,
    )

    feature_data = pd.concat(
        [
            panel[base_features].reset_index(drop=True),
            dummy_data.reset_index(drop=True),
        ],
        axis=1,
    )

    features = feature_data.columns.tolist()

    panel = pd.concat(
        [panel.reset_index(drop=True), dummy_data.reset_index(drop=True)],
        axis=1,
    )

    panel = panel.dropna(
        subset=["prev_month_sales"]
    ).reset_index(drop=True)

    validation_months = pd.date_range(
        start="2016-02-01",
        end="2016-12-01",
        freq="MS",
    )

    def make_model():
        return LinearRegression()

    predictions = rolling_origin_validate(
        panel=panel,
        features=features,
        make_model=make_model,
        months=validation_months,
    )

    # Series-level dollar residuals.
    predictions["residual"] = (
        predictions["Sales"] - predictions["Predicted_Sales"]
    )

    # Aggregate actual and predicted sales by month first.
    monthly = (
        predictions.groupby("MonthDate", as_index=False)
        .agg(
            actual=("Sales", "sum"),
            predicted=("Predicted_Sales", "sum"),
        )
    )

    monthly["residual"] = monthly["actual"] - monthly["predicted"]

    profile = {
        "metadata": {
            "model": "Version 2 OLS",
            "validation_method": "Monthly rolling-origin refit",
            "validation_start": "2016-02-01",
            "validation_end": "2016-12-01",
            "minimum_training_observations_per_series": 24,
            "residual_definition": "actual_sales - clipped_predicted_sales",
            "percentiles": [10, 90],
            "source": "Day 14 M0 rolling-origin validation",
            "series_prediction_count": int(len(predictions)),
            "total_prediction_count": int(len(monthly)),
            "series_count": int(
                predictions[["Region", "Category"]]
                .drop_duplicates()
                .shape[0]
            ),
        },
        "series_level": {
            "residual_p10": float(predictions["residual"].quantile(0.10)),
            "residual_p90": float(predictions["residual"].quantile(0.90)),
            "residuals": predictions[
                ["MonthDate", "Region", "Category", "Sales",
                 "Predicted_Sales", "residual"]
            ].assign(
                MonthDate=lambda x: x["MonthDate"].dt.strftime("%Y-%m-%d")
            ).to_dict(orient="records"),
        },
        "total_level": {
            "residual_p10": float(monthly["residual"].quantile(0.10)),
            "residual_p90": float(monthly["residual"].quantile(0.90)),
            "residuals": monthly.assign(
                MonthDate=lambda x: x["MonthDate"].dt.strftime("%Y-%m-%d")
            ).to_dict(orient="records"),
        },
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(profile, file, indent=4)

    print("Error profile saved:", OUTPUT_FILE)
    print("Series predictions:", len(predictions))
    print("Monthly total predictions:", len(monthly))
    print("\nSeries-level residual percentiles:")
    print("P10:", profile["series_level"]["residual_p10"])
    print("P90:", profile["series_level"]["residual_p90"])
    print("\nTotal-level residual percentiles:")
    print("P10:", profile["total_level"]["residual_p10"])
    print("P90:", profile["total_level"]["residual_p90"])

    return profile


if __name__ == "__main__":
    build_profile()
