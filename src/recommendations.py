"""Assemble inputs for the existing rules engine (Day 16 notebook logic)."""

import json
from pathlib import Path

import joblib
import pandas as pd

from src.features import add_features, build_monthly_panel
from src.metrics import discount_band_metrics, state_metrics, subcategory_metrics
from src.rules import run_all_rules
from src.train import predict_sales
from src.forecast import load_artifacts, forecast_next_month
from src.features import add_features, build_monthly_panel

MODEL_DIR = Path(__file__).resolve().parent.parent / "models"

RULES_CONFIG = {
    "r1_min_sales": 40000,
    "r2_loss_rate_pct": 80,
    "r3_min_sales": 50000,
    "r4_low_margin_pct": 5,
    "r5_change_pct": 25,
}




def build_forecast_metrics(df, model_dir=MODEL_DIR):
    """Build recommendation metrics using the shared forecast pipeline."""

    panel = add_features(build_monthly_panel(df))

    model, features = load_artifacts(model_dir)

    series_forecasts, total = forecast_next_month(
        panel=panel,
        model=model,
        features=features,
    )

    totals = panel.groupby("MonthDate")["Sales"].sum()

    forecast_month = pd.Timestamp(total["forecast_month"])
    forecast = total["forecast"]

    comparison_month = forecast_month - pd.DateOffset(years=1)

    if comparison_month not in totals.index:
        raise ValueError(
            f"Cannot compare {forecast_month:%B %Y} with "
            f"{comparison_month:%B %Y}: previous-year data is unavailable."
        )

    last_year = float(totals.loc[comparison_month])
    trailing = float(totals.tail(3).mean())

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