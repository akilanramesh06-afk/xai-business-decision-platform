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
    """Total January 2018 forecast compared with history (read-only model use)."""
    panel = add_features(build_monthly_panel(df))
    latest = panel.sort_values("MonthDate").groupby(
        ["Region", "Category"], as_index=False).tail(1)

    # The model and R5 label are specific to a history ending December 2017.
    if latest["MonthDate"].max() != pd.Timestamp("2017-12-01"):
        raise ValueError("R5 expects data ending in December 2017.")

    rows = latest[["Region", "Category"]].copy()
    rows["prev_month_sales"] = latest["Sales"]
    rows["Month"] = 1
    rows["t"] = 48

    features = json.loads((Path(model_dir) / "features.json").read_text("utf-8"))
    # No drop_first: reindex keeps exactly the trained columns. (With a single
    # forecast month, drop_first would discard it; January is the baseline.)
    X = pd.get_dummies(rows, columns=["Region", "Category", "Month"], dtype=int)
    X = X.reindex(columns=features, fill_value=0)
    model = joblib.load(Path(model_dir) / "sales_model.joblib")
    forecast = predict_sales(model, X).sum()

    totals = panel.groupby("MonthDate")["Sales"].sum()
    last_year = totals.loc["2017-01-01"]
    trailing = totals.loc["2017-10-01":"2017-12-01"].mean()

    return pd.DataFrame([{
        "forecast_sales": forecast,
        "last_year_sales": last_year,
        "change_vs_last_year_pct": (forecast - last_year) / last_year * 100,
        "trailing_3m_average": trailing,
        "change_vs_trailing_3m_pct": (forecast - trailing) / trailing * 100,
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