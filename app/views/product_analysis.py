
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import charts

from src.metrics import subcategory_metrics, discount_band_metrics
from src.discount_bands import add_discount_band, DISCOUNT_BAND_ORDER


def product_metrics(data):
    """Aggregate product-level performance using Product ID."""
    return (
        data.groupby("Product ID")
        .agg(
            Product_Name=("Product Name", "first"),
            Sub_Category=("Sub-Category", "first"),
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum"),
            Order_Lines=("Order ID", "size"),
        )
        .reset_index()
        .sort_values("Profit", ascending=False)
    )


def discount_subcategory_heatmap(data):
    """Calculate loss rates and sample sizes by subcategory and discount band."""
    banded = add_discount_band(data)

    result = (
        banded.groupby(
            ["Sub-Category", "Discount_Band"],
            observed=True,
        )
        .agg(
            Order_Lines=("Is_Loss", "size"),
            Loss_Rate=("Is_Loss", lambda x: x.mean() * 100),
        )
        .reset_index()
    )

    return result


def product_analysis(data):
    """Product profitability, discount exposure and product ranking."""

    if data.empty:
        st.warning("No records match the selected filters.")
        return

    # Subcategory margin chart
    st.subheader("Subcategory profitability")

    subcategories = subcategory_metrics(data).sort_values("margin_pct")

    fig = go.Figure(
        go.Bar(
            x=subcategories["margin_pct"],
            y=subcategories["Sub-Category"],
            orientation="h",
            marker_color=[
                charts.RED if value < 0 else charts.GREEN
                for value in subcategories["margin_pct"]
            ],
            customdata=subcategories[["sales", "profit"]].values,
            hovertemplate=(
                "%{y}<br>"
                "Margin: %{x:.2f}%<br>"
                "Sales: $%{customdata[0]:,.2f}<br>"
                "Profit: $%{customdata[1]:,.2f}"
                "<extra></extra>"
            ),
        )
    )

    fig.add_vline(x=0, line_dash="dash", line_color="white")
    fig.update_layout(
        xaxis_title="Profit margin (%)",
        yaxis_title="Subcategory",
        template="plotly_dark",
    )

    charts.show(fig, "Profit Margin by Subcategory", 520)

    # Product ranking
    st.subheader("Product ranking by profit")

    products = product_metrics(data)

    top_n = st.slider(
        "Number of products",
        min_value=5,
        max_value=25,
        value=10,
        key="product_top_n",
        help="Choose how many products to display, ranked by total profit."
    )

    ranking = st.radio(
        "Ranking direction",
        ["Top products", "Bottom products"],
        horizontal=True,
        key="product_ranking",
        help="Switch between the highest-profit and lowest-profit products."
    )

    if ranking == "Top products":
        selected_products = products.nlargest(top_n, "Profit")
    else:
        selected_products = products.nsmallest(top_n, "Profit")

    st.dataframe(
        selected_products,
        hide_index=True,
        width="stretch",
        column_config={
            "Sales": st.column_config.NumberColumn(format="$%.2f"),
            "Profit": st.column_config.NumberColumn(format="$%.2f"),
            "Quantity": st.column_config.NumberColumn(format="%d"),
            "Order_Lines": st.column_config.NumberColumn(format="%d"),
        },
    )

    # Discount band metrics
    st.subheader("Loss rate by discount band")

    discount = discount_band_metrics(data)
    banded = add_discount_band(data)

    band_counts = (
        banded.groupby("Discount_Band", observed=True)
        .size()
        .rename("order_lines")
        .reset_index()
    )

    discount = discount.merge(
        band_counts,
        on="Discount_Band",
        how="left",
    )

    discount = discount[
        discount["Discount_Band"].astype(str) != "Unknown"
    ]

    discount["Discount_Band"] = pd.Categorical(
        discount["Discount_Band"],
        categories=DISCOUNT_BAND_ORDER,
        ordered=True,
    )

    discount = discount.sort_values("Discount_Band")

    left, right = st.columns(2)

    with left:
        fig = go.Figure(
            go.Bar(
                x=discount["Discount_Band"].astype(str),
                y=discount["loss_rate_pct"],
                marker_color=[
                    charts.RED if value >= 80 else charts.BLUE
                    for value in discount["loss_rate_pct"]
                ],
                customdata=discount["orders"],
                hovertemplate=(
                    "%{x}<br>"
                    "Loss rate: %{y:.2f}%<br>"
                    "Order lines: %{customdata:,}"
                    "<extra></extra>"
                ),
            )
        )

        fig.update_layout(
            title="Loss Rate by Discount Band",
            yaxis_title="Loss rate (%)",
            template="plotly_dark",
        )

        charts.show(fig, "Loss Rate by Discount Band", 350)

    with right:
        st.dataframe(
            discount[
                ["Discount_Band", "orders", "loss_rate_pct", "average_discount"]
            ],
            hide_index=True,
            width="stretch",
            column_config={
                "Product_Name": "Product Name",
                "Sub_Category": "Sub-Category",
                "Order_Lines": st.column_config.NumberColumn(
                "Order lines",
                format="%d",
                ),
                "Discount_Band": "Discount band",
                "orders": st.column_config.NumberColumn(
                    "Order lines", format="%d"
                ),
                "loss_rate_pct": st.column_config.NumberColumn(
                    "Loss rate", format="%.2f%%"
                ),
                "average_discount": st.column_config.NumberColumn(
                    "Average discount", format="percent"
                ),
            },
        )

    # Subcategory x discount-band heatmap
    st.subheader("Subcategory × discount-band loss exposure")

    heatmap_data = discount_subcategory_heatmap(data)

    rate_pivot = heatmap_data.pivot(
        index="Sub-Category",
        columns="Discount_Band",
        values="Loss_Rate",
    ).reindex(columns=DISCOUNT_BAND_ORDER[:4])

    count_pivot = heatmap_data.pivot(
        index="Sub-Category",
        columns="Discount_Band",
        values="Order_Lines",
    ).reindex(columns=DISCOUNT_BAND_ORDER[:4])

    hover_text = []

    for subcategory in rate_pivot.index:
        row = []
        for band in rate_pivot.columns:
            rate = rate_pivot.loc[subcategory, band]
            count = count_pivot.loc[subcategory, band]

            if pd.isna(rate):
                row.append("No records")
            else:
                row.append(
                    f"Loss rate: {rate:.2f}%<br>"
                    f"Order lines: {int(count):,}"
                )
        hover_text.append(row)

    heatmap = go.Figure(
        go.Heatmap(
            z=rate_pivot.values,
            x=rate_pivot.columns.astype(str),
            y=rate_pivot.index,
            text=hover_text,
            colorscale="RdYlGn_r",
            zmin=0,
            zmax=100,
            hovertemplate=(
                "%{y}<br>%{x}<br>%{text}<extra></extra>"
            ),
            colorbar_title="Loss rate (%)",
        )
    )

    charts.show(heatmap, "Loss Rate by Subcategory and Discount Band", 550)

    st.caption(
        "Hover over a cell to see its loss rate and sample size. "
        "Empty cells indicate no matching records."
    )

    # Product search
    st.subheader("Search products")

    search = st.text_input(
        "Search by product name",
        placeholder="Enter a product name...",
        key="product_search",
    )

    if search.strip():
        matches = products[
            products["Product_Name"].str.contains(
                search.strip(),
                case=False,
                na=False,
                regex=False,
            )
        ]

        if matches.empty:
            st.info("No matching products found.")
        else:
            st.dataframe(
                matches.rename(columns={
                    "Product_Name": "Product Name",
                    "Sub_Category": "Sub-Category",
                    }),
                    hide_index=True,
                    width="stretch",
                    )
