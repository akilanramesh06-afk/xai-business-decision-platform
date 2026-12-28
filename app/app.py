
import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd

from src.data import load_data

# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="XAI Business Decision Platform",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# Load data
# --------------------------------------------------

df = load_data()


# --------------------------------------------------
# Sidebar navigation
# --------------------------------------------------

st.sidebar.title("XAI Decision Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Business Overview",
        "Recommendations",
        "Prediction",
        "Explainable AI"
    ]
)


# --------------------------------------------------
# Business Overview
# --------------------------------------------------

if page == "Business Overview":

    st.title("Business Overview")
    st.caption(
        "Explore sales performance and business health "
        "using historical Superstore data."
    )

    # Filters
    st.sidebar.subheader("Filters")

    years = sorted(df["Year"].dropna().unique())

    selected_years = st.sidebar.multiselect(
        "Select Year",
        years,
        default=years
    )

    regions = sorted(df["Region"].dropna().unique())

    selected_regions = st.sidebar.multiselect(
        "Select Region",
        regions,
        default=regions
    )

    categories = sorted(df["Category"].dropna().unique())

    selected_categories = st.sidebar.multiselect(
        "Select Category",
        categories,
        default=categories
    )

    filtered_df = df[
        (df["Year"].isin(selected_years))
        & (df["Region"].isin(selected_regions))
        & (df["Category"].isin(selected_categories))
    ].copy()

    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    # KPI calculations
    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Profit"].sum()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    loss_rate = filtered_df["Is_Loss"].mean() * 100

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Sales",
        f"${total_sales:,.2f}"
    )

    col2.metric(
        "Total Profit",
        f"${total_profit:,.2f}"
    )

    col3.metric(
        "Profit Margin",
        f"{profit_margin:.2f}%"
    )

    col4.metric(
        "Loss Rate",
        f"{loss_rate:.2f}%"
    )

    st.divider()

    # Monthly sales trend
    st.subheader("Monthly Sales Trend")

    monthly_sales = (
        filtered_df
        .groupby("Order_Month_Date")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Order_Month_Date")
    )

    monthly_sales = monthly_sales.set_index("Order_Month_Date")

    st.line_chart(monthly_sales["Sales"])

    # Category and regional performance
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sales by Category")

        category_sales = (
            filtered_df.groupby("Category")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(category_sales)

    with col2:
        st.subheader("Sales by Region")

        region_sales = (
            filtered_df.groupby("Region")["Sales"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(region_sales)

    # Dataset preview
    with st.expander("View filtered dataset"):
        st.dataframe(filtered_df, use_container_width=True)


# --------------------------------------------------
# Recommendations placeholder
# --------------------------------------------------

elif page == "Recommendations":

    st.title("Business Recommendations")
    st.info(
        "Business rules and recommendation dashboard "
        "will be integrated here."
    )


# --------------------------------------------------
# Prediction placeholder
# --------------------------------------------------

elif page == "Prediction":

    st.title("Sales Prediction")
    st.info(
        "Forecasting interface will be implemented "
        "in Day 17."
    )


# --------------------------------------------------
# Explainable AI placeholder
# --------------------------------------------------

elif page == "Explainable AI":

    st.title("Explainable AI")
    st.info(
        "SHAP-based model explanations will be integrated "
        "in Day 17."
    )
