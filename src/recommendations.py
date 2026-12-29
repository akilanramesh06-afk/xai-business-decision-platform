"""Assemble inputs for the existing rules engine (Day 16 notebook logic)."""

import json
from pathlib import Path

import joblib
import pandas as pd

from src.features import add_features, build_monthly_panel
from src.metrics import discount_band_metrics, state_metrics, subcategory_metrics
from src.rules import run_all_rules
from src.train import predict_sales

MODEL_DIR = Path(__file__).resolve().parent.parent / "models"

RULES_CONFIG = {
    "r1_min_sales": 40000,
    "r2_loss_rate_pct": 80,
    "r3_min_sales": 50000,
    "r4_low_margin_pct": 5,
    "r5_change_pct": 25,
}



def build_forecast_metrics(df, model_dir=MODEL_DIR):
    """Forecast the month after the latest available month."""

    panel = add_features(build_monthly_panel(df))

    latest = (
        panel.sort_values("MonthDate")
        .groupby(["Region", "Category"], as_index=False)
        .tail(1)
    )

    latest_month = pd.Timestamp(latest["MonthDate"].max())
    forecast_month = latest_month + pd.offsets.MonthBegin(1)

    rows = latest[["Region", "Category"]].copy()

    # Use the latest observed sales as the previous-month feature.
    rows["prev_month_sales"] = latest["Sales"].to_numpy()

    # Derive the forecast month and trend index dynamically.
    rows["Month"] = forecast_month.month
    rows["t"] = latest["t"].to_numpy() + 1

    features = json.loads(
        (Path(model_dir) / "features.json").read_text("utf-8")
    )

    X = pd.get_dummies(
        rows,
        columns=["Region", "Category", "Month"],
        dtype=int
    )

    X = X.reindex(columns=features, fill_value=0)

    model = joblib.load(Path(model_dir) / "sales_model.joblib")
    forecast = predict_sales(model, X).sum()

    totals = panel.groupby("MonthDate")["Sales"].sum()

    # Compare with the same calendar month in the previous year.
    comparison_month = forecast_month - pd.DateOffset(years=1)

    if comparison_month not in totals.index:
        raise ValueError(
            f"Cannot compare {forecast_month:%B %Y} with "
            f"{comparison_month:%B %Y}: previous-year data is unavailable."
        )

    last_year = totals.loc[comparison_month]

    # Calculate the average of the latest three complete months.
    trailing = totals.tail(3).mean()

    return pd.DataFrame([{
        "forecast_month": forecast_month,
        "forecast_sales": forecast,
        "last_year_sales": last_year,
        "change_vs_last_year_pct": (
            (forecast - last_year) / last_year * 100
            if last_year != 0 else 0
        ),
        "trailing_3m_average": trailing,
        "change_vs_trailing_3m_pct": (
            (forecast - trailing) / trailing * 100
            if trailing != 0 else 0
        ),
    }])



def generate_recommendations(df):
    """Run all five rules. Returns (recommendations, forecast_metrics)."""
    forecast = build_forecast_metrics(df)
    metrics = {
        "subcategory": subcategory_metrics(df),
        "state": state_metrics(df),
        "discount": discount_band_metrics(df),
        "forecast": forecast,
    }
    return run_all_rules(metrics, RULES_CONFIG), forecast