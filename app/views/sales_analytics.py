
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import charts
import ui


def monthly_metrics(data):
    """Aggregate monthly sales and profit."""
    result = data.copy()
    result["Order_Month_Date"] = pd.to_datetime(
        result["Order_Month_Date"]
    )

    return (
        result.groupby("Order_Month_Date")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .reset_index()
        .sort_values("Order_Month_Date")
    )


def yearly_metrics(data):
    """Calculate annual sales, profit and YoY sales growth."""
    yearly = (
        data.groupby("Year")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .sort_index()
    )

    yearly["YoY Growth (%)"] = yearly["Sales"].pct_change() * 100

    return yearly.reset_index()


def breakdown_metrics(data, column):
    """Calculate sales and profit by a selected dimension."""
    return (
        data.groupby(column, observed=True)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .reset_index()
        .sort_values("Sales", ascending=False)
    )


def sales_analytics(data):
    """Sales trends, annual growth and business breakdowns."""

    if data.empty:
        st.warning("No records match the selected filters.")
        return

    st.subheader("Monthly performance")

    monthly = monthly_metrics(data)

    metric = st.radio(
        "Select metric",
        ["Sales", "Profit"],
        horizontal=True,
        key="sales_monthly_metric",
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=monthly["Order_Month_Date"],
            y=monthly[metric],
            mode="lines+markers",
            name=metric,
            line=dict(
                color=charts.BLUE if metric == "Sales" else charts.GREEN,
                width=2,
            ),
            hovertemplate=(
                "%{x|%b %Y}<br>"
                "$%{y:,.2f}<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        title=f"Monthly {metric}",
        xaxis_title="Month",
        yaxis_title=f"{metric} (USD)",
        yaxis_tickprefix="$",
        template="plotly_dark",
        height=380,
    )

    charts.show(fig, f"Monthly {metric}", 380)

    # Month x Year heatmap
    st.subheader("Monthly performance heatmap")

    heatmap_data = monthly.copy()
    heatmap_data["Year"] = heatmap_data["Order_Month_Date"].dt.year
    heatmap_data["Month"] = heatmap_data["Order_Month_Date"].dt.month

    pivot = heatmap_data.pivot(
        index="Month",
        columns="Year",
        values=metric,
    ).reindex(range(1, 13))

    heatmap = go.Figure(
        go.Heatmap(
            z=pivot.values,
            x=pivot.columns.astype(str),
            y=[
                "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
            ],
            colorscale="Blues",
            hovertemplate=(
                "Year: %{x}<br>Month: %{y}<br>"
                f"{metric}: $%{{z:,.2f}}<extra></extra>"
            ),
            colorbar_title=metric,
        )
    )

    charts.show(heatmap, f"{metric} by Month and Year", 420)

    # Annual growth
    st.subheader("Year-over-Year performance")

    annual = yearly_metrics(data)

    st.dataframe(
        annual,
        hide_index=True,
        width="stretch",
        column_config={
            "Year": st.column_config.NumberColumn("Year", format="%d"),
            "Sales": st.column_config.NumberColumn("Sales", format="$%.2f"),
            "Profit": st.column_config.NumberColumn("Profit", format="$%.2f"),
            "Orders": st.column_config.NumberColumn("Orders", format="%d"),
            "YoY Growth (%)": st.column_config.NumberColumn(
                "YoY Growth", format="%.2f%%"
            ),
        },
    )

    # Segment and shipping mode
    st.subheader("Sales breakdowns")

    left, right = st.columns(2)

    with left:
        segment = breakdown_metrics(data, "Segment")
        st.markdown("**Customer Segment**")
        st.dataframe(
            segment,
            hide_index=True,
            width="stretch",
            column_config={
                "Sales": st.column_config.NumberColumn(format="$%.2f"),
                "Profit": st.column_config.NumberColumn(format="$%.2f"),
            },
        )

    with right:
        shipping = breakdown_metrics(data, "Ship Mode")
        st.markdown("**Shipping Mode**")
        st.dataframe(
            shipping,
            hide_index=True,
            width="stretch",
            column_config={
                "Sales": st.column_config.NumberColumn(format="$%.2f"),
                "Profit": st.column_config.NumberColumn(format="$%.2f"),
            },
        )

    # Download filtered monthly data
    st.subheader("Export monthly data")

    csv = monthly.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download filtered monthly data",
        data=csv,
        file_name="filtered_monthly_sales.csv",
        mime="text/csv",
        key="download_monthly_sales",
    )
