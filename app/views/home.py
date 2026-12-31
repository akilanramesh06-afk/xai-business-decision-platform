
import pandas as pd
import streamlit as st

import ui
import charts
from src.insights import build_insights
from src.metrics import (
    summary_kpis,
    category_metrics,
    region_metrics,
    subcategory_metrics,
    discount_band_metrics,
)


def _build_insights(data):
    """Generate insights dynamically from the supplied dataset."""
    insights = []

    regions = region_metrics(data)
    categories = category_metrics(data)
    subcategories = subcategory_metrics(data)
    discounts = discount_band_metrics(data)

    if not regions.empty:
        best_region = regions.loc[regions["sales"].idxmax()]
        insights.append(
            (
                f'{best_region["Region"]} leads regional sales at '
                f'{ui.money(best_region["sales"])}.',
                "Regional Analysis",
            )
        )

    if not categories.empty:
        best_category = categories.loc[categories["margin_pct"].idxmax()]
        worst_category = categories.loc[categories["margin_pct"].idxmin()]

        insights.append(
            (
                f'{best_category["Category"]} has the strongest category '
                f'margin at {best_category["margin_pct"]:.2f}%.',
                "Sales Analytics",
            )
        )

        insights.append(
            (
                f'{worst_category["Category"]} has the weakest category '
                f'margin at {worst_category["margin_pct"]:.2f}%.',
                "Product Analysis",
            )
        )

    if not subcategories.empty:
        worst_subcategory = subcategories.loc[
            subcategories["margin_pct"].idxmin()
        ]
        insights.append(
            (
                f'{worst_subcategory["Sub-Category"]} has the lowest '
                f'sub-category margin at '
                f'{worst_subcategory["margin_pct"]:.2f}%.',
                "Product Analysis",
            )
        )

    known_discounts = discounts[
        discounts["Discount_Band"].astype(str) != "Unknown"
    ]

    if not known_discounts.empty:
        highest_loss = known_discounts.loc[
            known_discounts["loss_rate_pct"].idxmax()
        ]
        insights.append(
            (
                f'{highest_loss["Discount_Band"]} discount band has the '
                f'highest loss rate at '
                f'{highest_loss["loss_rate_pct"]:.2f}%.',
                "Product Analysis",
            )
        )

    return insights


def home(data):
    """Executive landing page using the complete dataset."""

    if data.empty:
        st.warning("No data is available for the Home page.")
        return

    st.info(
        "This page uses the complete historical dataset. "
        "Global sidebar filters do not change these figures."
    )

    st.markdown(
        """
        ### Business Decision Intelligence

        This platform analyses Superstore sales, profitability, product
        performance and regional trends. It combines descriptive analytics,
        forecasting, explainable AI and rule-based recommendations to help
        business analysts and managers identify risks and make informed
        decisions.
        """
    )

    # Headline KPIs
    k = summary_kpis(data)

    st.subheader("Business at a glance")

    ui.kpi_cards([
        ("💰", "Total Sales", ui.money(k["sales"]),
         "Complete historical sales", charts.BLUE),
        ("📈", "Total Profit", ui.money(k["profit"]),
         "Profit after losses", charts.GREEN if k["profit"] >= 0 else charts.RED),
        ("％", "Profit Margin",ui.percentage(k["margin_pct"]),
         "Profit divided by sales",
         charts.GREEN if k["margin_pct"] >= 0 else charts.RED),
        ("⚠️", "Loss Rate", ui.percentage(k["loss_rate_pct"]),
         "Share of order lines with losses", charts.RED),
    ])

    # Computed business insights
    st.subheader("Key business insights")

    insights = build_insights(data)
    for message, destination in insights:
        st.markdown(f"- **{message}**  \n  Explore: *{destination}*")

    # Dataset scope
    st.subheader("Dataset scope")

    first_date = data["Order Date"].min()
    last_date = data["Order Date"].max()

    a, b, c, d = st.columns(4)
    a.metric("Order lines", f"{len(data):,}")
    b.metric("Distinct orders", f'{data["Order ID"].nunique():,}')
    c.metric("Regions", f'{data["Region"].nunique():,}')
    d.metric("Categories", f'{data["Category"].nunique():,}')

    st.caption(
        f"Historical period: {first_date:%d %b %Y} to "
        f"{last_date:%d %b %Y}. "
        f"Currency: USD. Dataset: Superstore."
    )

    # Methods and limitations
    with st.expander("Methods, assumptions and limitations"):
        st.markdown(
            """
            **Forecasting**
            - The forecasting model uses historical monthly sales patterns.
            - Total-level validation WAPE is approximately 18%.
            - Series-level validation WAPE is approximately 45%.
            - Forecasts are estimates, not guaranteed future outcomes.

            **Explainable AI**
            - SHAP values describe how model features contribute to
              individual predictions.
            - SHAP contributions do not establish causation.

            **Recommendations**
            - Recommendations are generated using predefined business rules.
            - They are decision-support signals and require human review.
            - Historical associations do not prove that discounts or other
              factors caused a loss.
            """
        )

    # Navigation guide
    st.subheader("Explore the platform")

    pages = [
        ("Business Overview", "Headline KPIs and business performance."),
        ("Sales Analytics", "Monthly trends, growth and sales breakdowns."),
        ("Product Analysis", "Product profitability and discount exposure."),
        ("Regional Analysis", "State and regional profitability."),
        ("Prediction", "Explore the next-month sales forecast."),
        ("Explainable AI", "Understand model predictions using SHAP."),
        ("Recommendations", "Review rule-based business recommendations."),
    ]

    left, right = st.columns(2)

    for index, (page, description) in enumerate(pages):
        with (left if index % 2 == 0 else right):
            st.markdown(f"**{page}**")
            st.caption(description)
