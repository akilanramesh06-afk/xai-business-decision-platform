import sys
from datetime import datetime
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

import charts
import ui
import json
import shap

from src.explain import (
    explain_prediction,
    group_shap_contributions
)
from src.forecast import make_feature_rows
from src.forecast import load_artifacts, forecast_next_month
from src.features import build_monthly_panel, add_features
from src.data import DATA_FILE, load_data
from src.metrics import category_metrics, region_metrics, summary_kpis
from src.recommendations import generate_recommendations
from src.visualise import plot_subcategory_profitability

st.set_page_config(page_title="XAI Business Decision Platform",
                   page_icon="📊", layout="wide")
ui.setup()
@st.cache_data
def get_data():
    return load_data()


df = get_data()

PAGES = {
    "Business Overview": (":material/dashboard:", "Sales performance and business health."),
    "Recommendations": (":material/task_alt:", "Rule-based items for management review."),
    "Prediction": (":material/trending_up:", "Sales forecasting workspace."),
    "Explainable AI": (":material/psychology:", "SHAP model explanations."),
}


@st.cache_data
def recommendations(data):
    return generate_recommendations(data)

@st.cache_resource(show_spinner="Preparing SHAP explainer...")
def get_shap_explainer(model_path, model_mtime, background_X):
    """
    Create and cache a SHAP LinearExplainer.

    Cache is refreshed when the trained model file changes.
    """
    model, _ = load_artifacts(Path(model_path).parent)

    explainer = shap.LinearExplainer(
        model,
        background_X
    )

    return explainer

@st.cache_data
def build_shap_background():
    """Build historical feature data using the shared feature pipeline."""

    historical_panel = add_features(
        build_monthly_panel(df)
    )

    # Use the same feature construction as the Day 14 training notebook
    base_features = ["t", "prev_month_sales"]
    categorical_features = ["Region", "Category", "Month"]

    dummy_data = pd.get_dummies(
        historical_panel[categorical_features].astype(str),
        drop_first=True,
        dtype=int
    )

    feature_data = pd.concat(
        [
            historical_panel[base_features].reset_index(drop=True),
            dummy_data.reset_index(drop=True)
        ],
        axis=1
    )

    # Remove rows without previous-month sales
    valid_mask = historical_panel["prev_month_sales"].notna()

    feature_data = feature_data.loc[valid_mask].copy()

    # Enforce the saved model feature order
    _, saved_features = load_artifacts()

    feature_data = feature_data.reindex(
        columns=saved_features,
        fill_value=0
    )

    if list(feature_data.columns) != saved_features:
        raise ValueError("SHAP background feature order mismatch.")

    return feature_data.astype(float)

def calculate_shap_explanation(region, category, panel, model, features):
    """Calculate SHAP values for one Region × Category forecast."""

    # Get the shared background dataset
    background_X = build_shap_background()

    # Build the next-month forecast rows
    series_forecasts, total = forecast_next_month(
        panel=panel,
        model=model,
        features=features
    )

    selected = series_forecasts[
        (series_forecasts["Region"] == region) &
        (series_forecasts["Category"] == category)
    ]

    if selected.empty:
        raise ValueError("Selected Region × Category series not found.")

    # Reconstruct the exact feature row used by the forecast
    forecast_month = pd.Timestamp(total["forecast_month"])

    latest = (
        panel[
            (panel["Region"] == region) &
            (panel["Category"] == category)
        ]
        .sort_values("MonthDate")
        .iloc[-1]
    )

    rows = pd.DataFrame([{
        "Region": region,
        "Category": category,
        "Month": forecast_month.month,
        "t": (forecast_month.year - 2014) * 12 + forecast_month.month - 1,
        "prev_month_sales": float(latest["Sales"])
    }])

    X = make_feature_rows(rows, features)

    # Create cached SHAP explainer
    model_path = PROJECT_ROOT / "models" / "sales_model.joblib"
    model_mtime = model_path.stat().st_mtime

    explainer = get_shap_explainer(
        str(model_path),
        model_mtime,
        background_X
    )

    shap_values = explainer(X)

    # Check SHAP additivity against the raw model output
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


def calculate_global_shap_importance():
    """Calculate mean absolute SHAP importance across historical data."""

    background_X = build_shap_background()

    model_path = PROJECT_ROOT / "models" / "sales_model.joblib"
    model, features = load_artifacts()

    explainer = get_shap_explainer(
        str(model_path),
        model_path.stat().st_mtime,
        background_X
    )

    shap_values = explainer(background_X)
    values = np.asarray(shap_values.values)

    if values.ndim != 2 or values.shape[1] != len(features):
        raise ValueError("Global SHAP feature dimensions do not match.")

    feature_importance = np.abs(values).mean(axis=0)

    grouped = {
        "Region": 0.0,
        "Category": 0.0,
        "Month": 0.0,
        "Time Trend": 0.0,
        "Previous Month Sales": 0.0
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


def explainable_ai_page():
    st.subheader("Explainable AI")
    st.caption(
        "Understand which factors influence the model's sales forecast."
    )

    # Build historical panel
    panel = add_features(build_monthly_panel(df))

    # Load trained model
    model, features = load_artifacts()

    # Select series
    col1, col2 = st.columns(2)

    with col1:
        region = st.selectbox(
            "Select Region",
            sorted(df["Region"].dropna().unique()),
            key="shap_region"
        )

    with col2:
        category = st.selectbox(
            "Select Category",
            sorted(df["Category"].dropna().unique()),
            key="shap_category"
        )

    try:
        X, shap_values, raw_prediction = calculate_shap_explanation(
            region,
            category,
            panel,
            model,
            features
        )

        # Extract SHAP values and baseline
        shap_row = shap_values[0]
        base_value = float(
            np.asarray(shap_values.base_values).reshape(-1)[0]
        )

        grouped = group_shap_contributions(shap_row, features)

        explanation = explain_prediction(
            shap_row,
            base_value,
            features
        )

    except Exception as error:
        st.error(f"Could not generate explanation: {error}")
        return

    displayed_forecast = max(raw_prediction, 0.0)

    st.metric(
        "Forecast",
        f"${displayed_forecast:,.2f}"
    )

    st.caption(
        "Forecast source: shared Version 2 OLS model "
        "through src/forecast.py."
    )

    st.divider()

    # Grouped SHAP contribution chart
    st.subheader("What influenced this forecast?")

    contribution_data = pd.DataFrame(
        [
            {"Factor": name, "Contribution": value}
            for name, value in grouped.items()
        ]
    )

    contribution_data["Absolute"] = (
        contribution_data["Contribution"].abs()
    )

    contribution_data = contribution_data.sort_values(
        "Absolute",
        ascending=True
    )

    fig, ax = plt.subplots(figsize=(10, 4.5))

    colors = [
        "#34D399" if value >= 0 else "#F87171"
        for value in contribution_data["Contribution"]
    ]

    ax.barh(
        contribution_data["Factor"],
        contribution_data["Contribution"],
        color=colors
    )

    ax.axvline(0, color="white", linewidth=0.8)
    ax.set_xlabel("SHAP contribution (USD)")
    ax.set_title("Grouped Feature Contributions")
    ax.grid(axis="x", alpha=0.2)

    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "Positive contributions increase the forecast relative to "
        "the baseline. Negative contributions decrease it."
    )

    # Human-readable explanation
    st.subheader("Prediction explanation")
    st.text(explanation)

    # Detailed feature contributions
    st.subheader("Detailed feature contributions")

    with st.expander("View all 18 model features"):
        detailed = pd.DataFrame({
            "Feature": features,
            "SHAP Contribution": np.asarray(shap_row.values)
        })

        detailed["Direction"] = np.where(
            detailed["SHAP Contribution"] >= 0,
            "Positive",
            "Negative"
        )

        detailed["Absolute Contribution"] = (
            detailed["SHAP Contribution"].abs()
        )

        detailed = detailed.sort_values(
            "Absolute Contribution",
            ascending=False
        )

        st.dataframe(
            detailed[
                ["Feature", "SHAP Contribution", "Direction"]
            ],
            hide_index=True,
            width="stretch",
            column_config={
                "SHAP Contribution": st.column_config.NumberColumn(
                    "Contribution (USD)",
                    format="$%.2f"
                )
            }
        )

    st.info(
        "SHAP values explain how each input feature moves the model "
        "prediction away from its average training prediction. "
        "They describe model behaviour, not proof of causation."
    )
    st.divider()

    # Global SHAP importance
    st.subheader("Global Feature Importance")

    st.caption(
        "Average absolute SHAP contributions across the historical dataset."
    )

    try:
        global_importance = calculate_global_shap_importance()

        fig, ax = plt.subplots(figsize=(10, 5))

        global_importance.plot(
            kind="barh",
            ax=ax,
            color="#3B82F6"
        )

        ax.set_title("Global SHAP Importance by Business Factor")
        ax.set_xlabel("Mean absolute SHAP contribution (USD)")
        ax.set_ylabel("Business Factor")
        ax.grid(axis="x", alpha=0.2)

        fig.tight_layout()

        # Save the grouped chart without overwriting the original
        output_dir = PROJECT_ROOT / "reports" / "figures"
        output_dir.mkdir(parents=True, exist_ok=True)

        output_path = output_dir / "global_shap_grouped_importance.png"

        fig.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

        st.pyplot(fig)
        plt.close(fig)

        st.caption(
            f"Grouped global SHAP chart saved to: "
            f"{output_path.relative_to(PROJECT_ROOT)}"
        )

    except Exception as error:
        st.error(f"Could not calculate global SHAP importance: {error}")

def sidebar():
    with st.sidebar:
        ui.brand()
        page = st.radio("Navigation", list(PAGES),
                        format_func=lambda p: f"{PAGES[p][0]} {p}")
        st.subheader("Dataset filters")
        selections = {}
        for column in ("Year", "Region", "Category"):
            options = sorted(df[column].dropna().unique())
            selections[column] = st.multiselect(
                f"Select {column}", options, default=options, key=column)
        st.caption(f"{ui.VERSION} · Superstore dataset")
    mask = pd.Series(True, index=df.index)
    for column, values in selections.items():
        mask &= df[column].isin(values)
    return page, df[mask].copy()


def date_range(data):
    if data.empty:
        return "No matching records"
    return f"{data['Order Date'].min():%d %b %Y} – {data['Order Date'].max():%d %b %Y}"



def overview(data):
    if data.empty:
        st.warning("No records match the selected filters.")
        return

    k = summary_kpis(data)
    good, bad = charts.GREEN, charts.RED

    ui.kpi_cards([
        ("💵", "Total Sales", ui.money(k["sales"]), "Gross order value", charts.BLUE),
        ("📈", "Total Profit", ui.money(k["profit"]), "Net of losses",
         good if k["profit"] >= 0 else bad),
        ("％", "Profit Margin", f'{k["margin_pct"]:.2f}%', "Profit ÷ sales",
         good if k["margin_pct"] >= 0 else bad),
        ("⚠️", "Loss Rate", f'{k["loss_rate_pct"]:.2f}%',
         "Share of order lines at a loss", bad),
    ])

    st.write("")
    charts.monthly_trend(data)

    categories, regions = category_metrics(data), region_metrics(data)

    left, right = st.columns(2)

    with left:
        charts.horizontal_bar(categories, "Category", "sales", "Sales by Category")
        charts.horizontal_bar(categories, "Category", "profit", "Profit by Category")

    with right:
        charts.horizontal_bar(regions, "Region", "sales", "Sales by Region")
        charts.regional_performance(regions)

    # Sub-category profitability analysis
    subcategory_profit = (
        data.groupby("Sub-Category")
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum")
        )
    )

    subcategory_profit["Profit_Margin"] = (
        subcategory_profit["Total_Profit"]
        / subcategory_profit["Total_Sales"]
    ) * 100

    st.subheader("Sub-category Profitability")

    fig = plot_subcategory_profitability(
        subcategory_profit,
        output_dir=None
    )

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        regions[["Region", "sales", "profit", "margin_pct"]].astype(
            {"margin_pct": float}
        ),
        hide_index=True,
        width="stretch",
        column_config={
            "sales": st.column_config.NumberColumn("Sales", format="dollar"),
            "profit": st.column_config.NumberColumn("Profit", format="dollar"),
            "margin_pct": st.column_config.NumberColumn(
                "Profit margin", format="%.2f%%"
            ),
        }
    )

    st.subheader("Dataset summary")

    a, b, c, d = st.columns(4)
    a.metric("Order lines", f"{len(data):,}")
    b.metric("Orders", f'{data["Order ID"].nunique():,}')
    c.metric("States", data["State"].nunique())
    d.metric("Sub-categories", data["Sub-Category"].nunique())

    with st.expander("View filtered dataset"):
        st.dataframe(data, width="stretch")


def recommendations_page():
    records, forecast = recommendations(df)
    st.info("Rules run on the full 2014–2017 history, because their thresholds "
            "were set on it. Sidebar dataset filters do not apply here.")
    severity = records["severity"].value_counts()
    ui.kpi_cards([
        ("📋", "Total", len(records), "All five rules", charts.BLUE),
        ("🔴", "High severity", severity.get("High", 0), "Review first", "#F87171"),
        ("🟠", "Medium severity", severity.get("Medium", 0), "Investigate", "#FBBF24"),
    ])
    st.write("")
    selected = records
    filters = (("severity", "Severity"), ("rule_id", "Rule ID"), ("level", "Entity type"))
    for box, (column, label) in zip(st.columns(3), filters):
        chosen = box.multiselect(label, sorted(records[column].unique()),
                                 placeholder="All")
        if chosen:
            selected = selected[selected[column].isin(chosen)]
    st.caption(f"Showing {len(selected)} of {len(records)}")
    if selected.empty:
        st.warning("No recommendations match these filters.")
    for rule_id, group in selected.groupby("rule_id"):
        st.subheader(f"{rule_id} · {len(group)}")
        columns = st.columns(2)
        for i, row in enumerate(group.to_dict("records")):
            with columns[i % 2]:
                ui.recommendation_card(row)
    if "R5" not in set(records["rule_id"]):
        change = forecast.iloc[0]["change_vs_last_year_pct"]
        st.caption(f"R5 (forecast change) not triggered: January 2018 forecast is "
                   f"{change:.2f}% vs January 2017, within ±25%.")

def prediction_page():
    st.subheader("Sales Forecast")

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
            "This is an indicative range based on historical "
            "rolling-origin residuals, not a guaranteed prediction interval."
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


page, filtered = sidebar()
updated = f"{datetime.fromtimestamp(DATA_FILE.stat().st_mtime):%d %b %Y}"
ui.header(page, PAGES[page][1],
          date_range(df if page == "Recommendations" else filtered), updated)

if page == "Business Overview":
    overview(filtered)
elif page == "Recommendations":
    recommendations_page()
elif page == "Prediction":
    prediction_page()
else:
    explainable_ai_page()

