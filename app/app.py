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

import charts
import ui
from src.data import DATA_FILE, load_data
from src.metrics import category_metrics, region_metrics, summary_kpis
from src.recommendations import generate_recommendations
from src.visualise import plot_subcategory_profitability

st.set_page_config(page_title="XAI Business Decision Platform",
                   page_icon="📊", layout="wide")
ui.setup()
df = load_data()

PAGES = {
    "Business Overview": (":material/dashboard:", "Sales performance and business health."),
    "Recommendations": (":material/task_alt:", "Rule-based items for management review."),
    "Prediction": (":material/trending_up:", "Sales forecasting workspace."),
    "Explainable AI": (":material/psychology:", "SHAP model explanations."),
}


@st.cache_data
def recommendations(data):
    return generate_recommendations(data)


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


page, filtered = sidebar()
updated = f"{datetime.fromtimestamp(DATA_FILE.stat().st_mtime):%d %b %Y}"
ui.header(page, PAGES[page][1],
          date_range(df if page == "Recommendations" else filtered), updated)

if page == "Business Overview":
    overview(filtered)
elif page == "Recommendations":
    recommendations_page()
elif page == "Prediction":
    st.info("**Forecasting coming next.** The trained model in "
            "`models/sales_model.joblib` is ready to be connected here.")
else:
    st.info("**Explanations coming next.** `explain_prediction` in "
            "`src/explain.py` is ready to be connected here.")