import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from src.features import build_monthly_panel, add_features
from src.forecast import load_artifacts, forecast_next_month

PROJECT_ROOT = Path(__file__).resolve().parents[2]

def prediction_page(df):
    st.subheader("Sales Forecast")
    st.info(
        "This page uses the complete historical dataset. "
        "Global sidebar filters do not change forecast calculations. "
        "Use the Region and Category selectors below to explore forecasts."
    )

    st.caption(
        "Forecasts use the shared Version 2 OLS model "
        "through src/forecast.py."
    )

    # Build the full historical monthly panel
    panel = add_features(build_monthly_panel(df))

    # Load the trained model and its exact feature order
    model, features = load_artifacts()

    # Load historical residual profile
    error_profile_path = PROJECT_ROOT / "models" / "error_profile.json"

    with error_profile_path.open("r", encoding="utf-8") as file:
        error_profile = json.load(file)

    # Select region and category
    col1, col2 = st.columns(2)

    with col1:
        region = st.selectbox(
            "Region",
            ["All"] + sorted(df["Region"].dropna().unique().tolist()),
            key="forecast_region"
        )

    with col2:
        category = st.selectbox(
            "Category",
            ["All"] + sorted(df["Category"].dropna().unique().tolist()),
            key="forecast_category"
        )

    # Optional what-if input for one individual series
    override = None

    if region != "All" and category != "All":
        latest_row = panel[
            (panel["Region"] == region) &
            (panel["Category"] == category)
        ].sort_values("MonthDate").iloc[-1]

        previous_sales = st.number_input(
            "Previous month's sales (what-if)",
            min_value=0.0,
            value=float(latest_row["Sales"]),
            step=1000.0,
            help="Change this value to test its effect on the forecast."
        )

        override = {
            (region, category): previous_sales
        }

    else:
        st.info(
            "The what-if input is available when one Region "
            "and one Category are selected."
        )

    # Generate all forecasts through the shared function
    series_forecasts, total = forecast_next_month(
        panel=panel,
        model=model,
        features=features,
        prev_sales_override=override
    )

    forecast_month = pd.Timestamp(total["forecast_month"])

    # Select the forecast and corresponding historical data
    if region == "All" and category == "All":

        forecast_value = float(total["forecast"])

        selected_history = (
            panel.groupby("MonthDate")["Sales"]
            .sum()
            .reset_index()
        )

        residual_p10 = error_profile["total_level"]["residual_p10"]
        residual_p90 = error_profile["total_level"]["residual_p90"]

        range_available = True
        title = "Overall Business Forecast"

    elif region != "All" and category != "All":

        selected = series_forecasts[
            (series_forecasts["Region"] == region) &
            (series_forecasts["Category"] == category)
        ]

        if selected.empty:
            st.error("No forecast is available for this selection.")
            return

        forecast_value = float(selected.iloc[0]["forecast"])

        selected_history = panel[
            (panel["Region"] == region) &
            (panel["Category"] == category)
        ][["MonthDate", "Sales"]].copy()

        residual_p10 = error_profile["series_level"]["residual_p10"]
        residual_p90 = error_profile["series_level"]["residual_p90"]

        range_available = True
        title = f"{region} · {category} Forecast"

    elif region != "All":

        selected = series_forecasts[
            series_forecasts["Region"] == region
        ]

        forecast_value = float(selected["forecast"].sum())

        selected_history = (
            panel[panel["Region"] == region]
            .groupby("MonthDate")["Sales"]
            .sum()
            .reset_index()
        )

        range_available = False
        title = f"{region} Forecast"

    else:

        selected = series_forecasts[
            series_forecasts["Category"] == category
        ]

        forecast_value = float(selected["forecast"].sum())

        selected_history = (
            panel[panel["Category"] == category]
            .groupby("MonthDate")["Sales"]
            .sum()
            .reset_index()
        )

        range_available = False
        title = f"{category} Forecast"

    # Display forecast
    st.subheader(title)

    st.metric(
        f"Forecast for {forecast_month:%B %Y}",
        f"${forecast_value:,.2f}"
    )

    if range_available:
        lower = max(0, forecast_value + residual_p10)
        upper = max(0, forecast_value + residual_p90)

        st.caption(
            f"Indicative historical residual range: "
            f"${lower:,.2f} – ${upper:,.2f}"
        )

        st.caption(
            "Uncertainty estimate: Based on 132 series-level "
            "historical residual observations across 12 Region × "
            "Category series, covering February–December 2016. "
            "This is an empirical historical error range, not a "
            "guaranteed prediction interval."
        )

        st.caption(
            "Model validation: Forecast accuracy was additionally "
            "tested using monthly rolling-origin validation across "
            "January–December 2017. This validation measures forecast "
            "accuracy and does not expand the uncertainty estimation period."
        )
    else:
        st.caption(
            "A validated indicative range is not available for this "
            "partial aggregation."
        )

    # Compare with the same month in the previous year
    comparison_month = forecast_month - pd.DateOffset(years=1)

    previous_year = selected_history[
        pd.to_datetime(selected_history["MonthDate"]) == comparison_month
    ]["Sales"]

    if not previous_year.empty:
        last_year_sales = float(previous_year.iloc[0])

        if last_year_sales != 0:
            change = (
                (forecast_value - last_year_sales)
                / last_year_sales
            ) * 100

            st.metric(
                f"Compared with {comparison_month:%B %Y}",
                f"${last_year_sales:,.2f}",
                f"{change:+.2f}%"
            )

    # Historical chart with forecast
    chart_data = (
        selected_history.sort_values("MonthDate")
        .tail(24)
        .copy()
    )

    chart_data = pd.concat(
        [
            chart_data,
            pd.DataFrame({
                "MonthDate": [forecast_month],
                "Sales": [forecast_value]
            })
        ],
        ignore_index=True
    )

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        chart_data["MonthDate"],
        chart_data["Sales"],
        marker="o",
        label="Historical sales and forecast"
    )

    ax.axvline(
        forecast_month,
        linestyle="--",
        alpha=0.6,
        label="Forecast month"
    )

    ax.set_title("Monthly Sales: Historical + Forecast")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales ($)")
    ax.legend()
    ax.grid(alpha=0.2)

    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "2017 total-level validation WAPE: 17.74%. "
        "Approximate accuracy (100% − WAPE): 82.26%."
    )



