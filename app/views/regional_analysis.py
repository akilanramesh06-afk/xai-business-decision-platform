
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import charts

from src.metrics import region_category_metrics, state_metrics


def state_discount_comparison(data):
    """Compare transaction discounts in negative- and positive-profit states."""

    states = state_metrics(data)

    states["Profitability"] = states["profit"].apply(
        lambda value: (
            "Negative-profit state"
            if value < 0
            else "Positive-profit state"
        )
    )

    classified = data.merge(
        states[["State", "Profitability"]],
        on="State",
        how="left",
    )

    return (
        classified.groupby("Profitability", observed=True)
        .agg(
            Average_Discount=("Discount", "mean"),
            Order_Lines=("Order ID", "size"),
            States=("State", "nunique"),
        )
        .reset_index()
    )


def regional_finding(data):
    """Generate a finding for the Central region."""
    central = region_category_metrics(data)
    central = central[central["Region"] == "Central"]

    if central.empty:
        return "Central region data is unavailable under the current filters."

    worst = central.loc[central["margin_pct"].idxmin()]
    best = central.loc[central["margin_pct"].idxmax()]

    return (
        f"Central's weakest category is {worst['Category']} "
        f"with a margin of {worst['margin_pct']:.2f}%, "
        f"while {best['Category']} leads at "
        f"{best['margin_pct']:.2f}%."
    )


def regional_analysis(data):
    """Regional and state-level profitability analysis."""

    if data.empty:
        st.warning("No records match the selected filters.")
        return

    # Region x Category heatmap
    st.subheader("Regional profitability by category")

    regional = region_category_metrics(data)

    margin_pivot = regional.pivot(
        index="Region",
        columns="Category",
        values="margin_pct",
    )

    heatmap = go.Figure(
        go.Heatmap(
            z=margin_pivot.values,
            x=margin_pivot.columns,
            y=margin_pivot.index,
            colorscale="RdYlGn",
            zmid=0,
            text=margin_pivot.values,
            texttemplate="%{text:.2f}%",
            hovertemplate=(
                "Region: %{y}<br>"
                "Category: %{x}<br>"
                "Profit margin: %{z:.2f}%"
                "<extra></extra>"
            ),
            colorbar_title="Margin (%)",
        )
    )

    heatmap.update_layout(
        template="plotly_dark",
        height=350,
    )

    charts.show(heatmap, "Regional Category Profitability", 350)

    # State-level profitability
    st.subheader("State-level profitability")

    available_regions = sorted(data["Region"].dropna().unique())

    default_region = (
        "Central" if "Central" in available_regions
        else available_regions[0]
    )

    selected_region = st.selectbox(
        "Select region",
        available_regions,
        index=available_regions.index(default_region),
        key="regional_state_selector",
    )

    state_data = data[data["Region"] == selected_region]
    states = state_metrics(state_data).sort_values("margin_pct")

    fig = go.Figure(
        go.Bar(
            x=states["margin_pct"],
            y=states["State"],
            orientation="h",
            marker_color=[
                charts.RED if value < 0 else charts.GREEN
                for value in states["margin_pct"]
            ],
            customdata=states[["sales", "profit"]].values,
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
        title=f"Profit Margin by State: {selected_region}",
        xaxis_title="Profit margin (%)",
        yaxis_title="State",
        template="plotly_dark",
        height=max(450, len(states) * 24),
    )

    charts.show(fig, f"State Profitability - {selected_region}", max(450, len(states) * 24))

    # Discount comparison
    st.subheader("Discount patterns by state profitability")

    comparison = state_discount_comparison(data)

    st.dataframe(
        comparison,
        hide_index=True,
        width="stretch",
        column_config={
            "Profitability": "State profitability",
            "Average_Discount": st.column_config.NumberColumn(
                "Average discount",
                format="percent",
            ),
            "Order_Lines": st.column_config.NumberColumn(
                "Order lines",
                format="%d",
            ),
            "States": st.column_config.NumberColumn(
                "Number of states",
                format="%d",
            ),
        },
    )

    # Central region finding
    st.subheader("Central region finding")

    st.info(regional_finding(data))
