"""Reusable Plotly charts."""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

BLUE, TEAL, GREEN, RED = "#3B82F6", "#14B8A6", "#34D399", "#F87171"


def show(fig, title, height=320):
    fig.update_layout(
        title=title, height=height, template="plotly_dark",
        paper_bgcolor="#131C2E", plot_bgcolor="#131C2E",
        margin=dict(l=10, r=20, t=50, b=10),
        legend=dict(orientation="h", y=1.02, yanchor="bottom", x=1, xanchor="right"))
    fig.update_xaxes(gridcolor="#243047", automargin=True)
    fig.update_yaxes(gridcolor="#243047", automargin=True)
    st.plotly_chart(fig, width="stretch", theme=None,
                    config={"displayModeBar": False})


def monthly_trend(df):
    monthly = df.groupby("Order_Month_Date")["Sales"].sum()
    monthly.index = pd.to_datetime(monthly.index)
    # Excluded or empty months stay as gaps instead of being bridged.
    monthly = monthly.reindex(pd.date_range(
        monthly.index.min(), monthly.index.max(), freq="MS"))
    fig = go.Figure(go.Scatter(
        x=monthly.index, y=monthly, mode="lines+markers", line=dict(color=BLUE, width=2),
        hovertemplate="%{x|%b %Y}<br>Sales $%{y:,.2f}<extra></extra>"))
    fig.update_xaxes(tickformat="%b %Y")
    fig.update_yaxes(tickprefix="$", title="Sales (USD)")
    show(fig, "Monthly Sales Trend")


def horizontal_bar(data, label, value, title):
    data = data.sort_values(value)
    colours = [RED if v < 0 else (GREEN if value == "profit" else BLUE) for v in data[value]]
    fig = go.Figure(go.Bar(
        x=data[value], y=data[label], orientation="h", marker_color=colours,
        hovertemplate="%{y}<br>$%{x:,.2f}<extra></extra>"))
    fig.update_xaxes(tickprefix="$", title=f"{value.title()} (USD)")
    show(fig, title, 280)


def regional_performance(data):
    fig = go.Figure()
    for column, colour in (("sales", BLUE), ("profit", TEAL)):
        fig.add_bar(
            x=data["Region"], y=data[column], name=column.title(), marker_color=colour,
            customdata=data["margin_pct"].astype(float),
            hovertemplate="%{x}<br>$%{y:,.2f}<br>Margin %{customdata:.2f}%<extra></extra>")
    fig.update_yaxes(tickprefix="$", title="USD")
    show(fig, "Regional Performance")