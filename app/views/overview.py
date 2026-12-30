import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import charts
import ui

from src.metrics import category_metrics, region_metrics, summary_kpis
from src.visualise import plot_subcategory_profitability

def date_range(data):
    if data.empty:
        return "No matching records"
    return f"{data['Order Date'].min():%d %b %Y} to {data['Order Date'].max():%d %b %Y}"


def overview(data):
    if data.empty:
        st.warning("No records match the selected filters.")
        return

    k = summary_kpis(data)
    good, bad = charts.GREEN, charts.RED

    ui.kpi_cards([
        ("💰", "Total Sales", ui.money(k["sales"]), "Gross order value", charts.BLUE),
        ("📈", "Total Profit", ui.money(k["profit"]), "Net of losses",
         good if k["profit"] >= 0 else bad),
        ("％", "Profit Margin", ui.percentage(k["margin_pct"]), "Profit · sales",
         good if k["margin_pct"] >= 0 else bad),
        ("⚠️", "Loss Rate", ui.percentage(k["loss_rate_pct"]),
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





