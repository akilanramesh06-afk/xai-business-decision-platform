"""Reusable business visualisations for the Superstore analysis.

Expected inputs:
- discount_analysis: columns Discount_Band, Transactions, Loss_Rate.
- subcategory_analysis: columns Sub-Category, Discount_Band, Transactions, Loss_Rate.
- monthly_sales: columns Year, Month, Sales.
- subcategory_profit: index named Sub-Category; column Profit_Margin.
- central_states: state index; columns Profit_Margin, Average_Discount, Transactions.
- sorted_sales: columns Product ID, Product Name, Sales (one row per ID-name combination).
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter

LOSS_RED = "#C0392B"
NEUTRAL = "#7F8C8D"
CAUTION_AMBER = "#D4A017"
DISCOUNT_ORDER = ["None", "Low", "Mid", "High"]
DISCOUNT_PALETTE = {
    "None": NEUTRAL,
    "Low": "#AAB2B4",
    "Mid": "#D97941",
    "High": LOSS_RED,
}


def save_fig(fig, output_dir=None, filename=None):
    """
    Optionally save a figure and return it.
    Displaying and closing the figure is handled by the caller.
    """
    fig.tight_layout()

    if output_dir is not None:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        output_path = output_dir / filename
        fig.savefig(output_path, dpi=300, bbox_inches="tight")

    return fig

def plot_discount_loss_rate(discount_analysis, output_dir=None):
    """Plot loss rates and transaction counts by band.

    Expected columns: Discount_Band, Transactions, Loss_Rate.
    Loss_Rate must be expressed as a percentage from 0 to 100.
    """
    required = {"Discount_Band", "Transactions", "Loss_Rate"}
    missing = required.difference(discount_analysis.columns)
    if missing:
        raise ValueError(f"discount_analysis is missing columns: {sorted(missing)}")

    data = discount_analysis.set_index("Discount_Band").reindex(DISCOUNT_ORDER).reset_index()
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = [
        NEUTRAL if band in ["None", "Low"] else LOSS_RED
        for band in data["Discount_Band"]
    ]
    bars = ax.bar(data["Discount_Band"], data["Loss_Rate"], color=colors, width=0.6)

    for bar, rate, count in zip(bars, data["Loss_Rate"], data["Transactions"]):
        ax.annotate(
            f"{rate:.1f}%",
            (bar.get_x() + bar.get_width() / 2, rate),
            xytext=(0, 5), textcoords="offset points",
            ha="center", va="bottom", fontsize=9
        )

    ax.set_xticks(
        range(len(data)),
        [f"{band}\n(n={int(count):,})" for band, count in zip(data["Discount_Band"], data["Transactions"])]
    )
    ax.set_title(
        "Transaction Loss Rates Rise Sharply Across Higher Discount Bands",
        fontsize=13, fontweight="bold"
    )
    ax.set_xlabel("Discount Band and Transaction Count")
    ax.set_ylabel("Transactions with a Loss (%)")
    ax.set_ylim(0, 115)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    return save_fig(fig, output_dir, "chart1_discount_loss_rate.png")


def plot_subcategory_discount_loss(discount_analysis,subcategory_analysis, output_dir=None):
    """Compare loss rates and sample sizes by sub-category and discount band.

    Expected columns: Sub-Category, Discount_Band, Transactions, Loss_Rate.
    Missing combinations are labelled 'No data'; observed zero rates are labelled 0%.
    Loss_Rate must be expressed as a percentage from 0 to 100.
    """
    required = {"Sub-Category", "Discount_Band", "Transactions", "Loss_Rate"}
    missing = required.difference(subcategory_analysis.columns)
    if missing:
        raise ValueError(f"subcategory_analysis is missing columns: {sorted(missing)}")

    categories = ["Binders", "Phones", "Tables"]
    lookup = {
        (row["Sub-Category"], str(row["Discount_Band"])): row
        for _, row in subcategory_analysis.iterrows()
    }

    fig, ax = plt.subplots(figsize=(12, 6.5))
    x = np.arange(len(categories))
    width = 0.19

    for j, band in enumerate(DISCOUNT_ORDER):
        positions = x + (j - 1.5) * width
        for i, category in enumerate(categories):
            row = lookup.get((category, band))
            xpos = positions[i]
            if row is None or pd_is_missing(row.get("Transactions")) or int(row["Transactions"]) == 0:
                ax.text(xpos, 4, "No data", ha="center", va="bottom", rotation=90, fontsize=7, color="#555555")
                continue

            rate = float(row["Loss_Rate"])
            count = int(row["Transactions"])
            ax.bar(
                xpos, rate, width=width * 0.92,
                color=DISCOUNT_PALETTE[band],
                label=band if i == 0 else None
            )
            label_y = max(rate, 0) + 2.0
            ax.text(
                xpos, label_y, f"{rate:.1f}%\n(n={count:,})",
                ha="center", va="bottom", fontsize=7, rotation=0
            )

    ax.set_xticks(x, categories)
    ax.set_title(
        "Discount-Related Loss Rates Differ by Sub-Category",
        fontsize=13, fontweight="bold"
    )
    ax.set_xlabel("Sub-Category")
    ax.set_ylabel("Transactions with a Loss (%)")
    ax.set_ylim(0, 120)
    legend_handles = [
        Patch(facecolor=DISCOUNT_PALETTE[band], label=band)
        for band in DISCOUNT_ORDER
    ]
    ax.legend(handles=legend_handles, title="Discount Band", ncols=4, loc="upper left")
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    return save_fig(fig, output_dir, "chart1b_subcategory_discount_loss.png")


def pd_is_missing(value):
    """Small local helper to safely test optional scalar values."""
    return value is None or (isinstance(value, float) and np.isnan(value))


def plot_sales_seasonality(monthly_sales, output_dir=None):
    """Plot monthly sales for each year using a light-to-dark blue sequence.

    Expected columns: Year, Month (1-12), Sales (monthly total in USD).
    """
    required = {"Year", "Month", "Sales"}
    missing = required.difference(monthly_sales.columns)
    if missing:
        raise ValueError(f"monthly_sales is missing columns: {sorted(missing)}")

    years = sorted(monthly_sales["Year"].unique())
    blues = sns.color_palette("Blues", n_colors=len(years) + 2)[2:]

    fig, ax = plt.subplots(figsize=(13, 6))
    sns.lineplot(
        data=monthly_sales,
        x="Month", y="Sales", hue="Year",
        hue_order=years, palette=blues,
        marker="o", linewidth=2.5, ax=ax
    )

    # Highlight September through December, the consistently strong period.
    ax.axvspan(8.6, 12.4, color="#F4D03F", alpha=0.10, zorder=0)

    month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    ax.set_xticks(range(1, 13), month_labels)
    ax.set_title(
        "September–December Contributes 50–54% of Annual Sales",
        fontsize=14, fontweight="bold"
    )
    ax.set_xlabel("Month")
    ax.set_ylabel("Monthly Sales (USD)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"${value / 1000:,.0f}K"))
    ax.legend(title="Year")
    ax.grid(alpha=0.25)
    return save_fig(fig, output_dir, "chart2_sales_seasonality.png")


def plot_subcategory_profitability(subcategory_profit, output_dir=None):
    """Plot profit margins by sub-category, distinguishing losses and thin margins.

    Expected input: DataFrame indexed by Sub-Category with numeric Profit_Margin (%).
    Negative margins are red; margins from 0% to under 2% are amber.
    """
    if "Profit_Margin" not in subcategory_profit.columns:
        raise ValueError("subcategory_profit must contain Profit_Margin")

    data = subcategory_profit.sort_values("Profit_Margin", ascending=True)
    margins = data["Profit_Margin"].astype(float)
    colors = [
        LOSS_RED if margin < 0 else CAUTION_AMBER if margin < 2 else NEUTRAL
        for margin in margins
    ]

    fig, ax = plt.subplots(figsize=(12, 8))
    bars = ax.barh(data.index.astype(str), margins, color=colors)
    ax.axvline(0, color="black", linewidth=1.2)

    for bar, value in zip(bars, margins):
        if value < 0:
            ax.text(
                value - 0.25, bar.get_y() + bar.get_height() / 2,
                f"{value:.2f}%", va="center", ha="right", fontsize=9
            )
        else:
            ax.text(
                value + 0.25, bar.get_y() + bar.get_height() / 2,
                f"{value:.2f}%", va="center", ha="left", fontsize=9
            )

    ax.set_title(
        "Tables, Bookcases and Supplies Generate Negative Profit Margins",
        fontsize=14, fontweight="bold"
    )
    ax.set_xlabel("Profit Margin (%)")
    ax.set_ylabel("Sub-Category")
    ax.set_xlim(-12, max(5, float(margins.max()) + 5))
    ax.grid(axis="x", alpha=0.25)
    ax.grid(axis="y", visible=False)
    ax.set_axisbelow(True)
    return save_fig(fig, output_dir, "chart3_subcategory_profitability.png")


def plot_central_state_profitability(central_states, output_dir=None):
    """Plot Central state margins and compare Illinois/Texas discounts with other states.

    Expected input: DataFrame indexed by State with Profit_Margin (%),
    Average_Discount (0-1 fraction), and Transactions (row count).
    The comparison average for the other 11 states is transaction-weighted.
    """
    required = {"Profit_Margin", "Average_Discount", "Transactions"}
    missing = required.difference(central_states.columns)
    if missing:
        raise ValueError(f"central_states is missing columns: {sorted(missing)}")

    data = central_states.sort_values("Profit_Margin", ascending=True).copy()
    colors = [LOSS_RED if margin < 0 else NEUTRAL for margin in data["Profit_Margin"]]

    fig, ax = plt.subplots(figsize=(12, 8))
    bars = ax.barh(data.index.astype(str), data["Profit_Margin"], color=colors)
    ax.axvline(0, color="black", linewidth=1.2)

    for bar, margin in zip(bars, data["Profit_Margin"]):
        if margin >= 0:
            ax.text(
                margin + 0.4, bar.get_y() + bar.get_height() / 2,
                f"{margin:.1f}%", va="center", ha="left", fontsize=9
            )
        else:
            ax.text(
                margin / 2, bar.get_y() + bar.get_height() / 2,
                f"{margin:.1f}%", va="center", ha="center",
                color="white", fontweight="bold", fontsize=9
            )

    illinois_discount = float(data.loc["Illinois", "Average_Discount"])
    texas_discount = float(data.loc["Texas", "Average_Discount"])
    comparison = data.drop(index=["Illinois", "Texas"])
    other_states_discount = float(
        np.average(comparison["Average_Discount"], weights=comparison["Transactions"])
    )

    ax.set_title(
        "Illinois and Texas Have the Central Region's Lowest Profit Margins",
        fontsize=14, fontweight="bold"
    )
    ax.set_xlabel("Profit Margin (%)")
    ax.set_ylabel("Central Region State")
    ax.set_xlim(-19, 42)
    ax.text(
        0.01, -0.13,
        "Average discount (transaction-weighted): "
        f"Illinois {illinois_discount:.1%} | Texas {texas_discount:.1%} | "
        f"Other 11 states {other_states_discount:.1%}",
        transform=ax.transAxes, fontsize=9
    )
    ax.grid(axis="x", alpha=0.25)
    ax.grid(axis="y", visible=False)
    ax.set_axisbelow(True)
    return save_fig(fig, output_dir, "chart4_central_state_profitability.png")


def plot_product_pareto(sorted_sales, output_dir=None):
    """Plot cumulative sales share by product ID-name combination.

    Expected columns: Product ID, Product Name, Sales. Each row must represent
    one distinct Product ID + Product Name combination, not one transaction.
    """
    required = {"Product ID", "Product Name", "Sales"}
    missing = required.difference(sorted_sales.columns)
    if missing:
        raise ValueError(f"sorted_sales is missing columns: {sorted(missing)}")

    data = sorted_sales.copy().sort_values("Sales", ascending=False).reset_index(drop=True)
    if data.empty or data["Sales"].sum() <= 0:
        raise ValueError("sorted_sales must contain positive total sales")

    total_combinations = len(data)
    unique_ids = data["Product ID"].nunique()
    data["Cumulative_Sales_Share"] = data["Sales"].cumsum() / data["Sales"].sum() * 100
    data["Product_Share"] = np.arange(1, total_combinations + 1) / total_combinations * 100

    products_for_80 = int(data["Cumulative_Sales_Share"].ge(80).to_numpy().argmax() + 1)
    product_share_80 = products_for_80 / total_combinations * 100

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(
        data["Product_Share"], data["Cumulative_Sales_Share"],
        linewidth=2.5, color="#2874A6"
    )
    ax.axhline(80, color=LOSS_RED, linestyle="--", label="80% of total sales")
    ax.axvline(
        product_share_80, color=NEUTRAL, linestyle="--",
        label=f"{products_for_80} combinations ({product_share_80:.1f}%)"
    )
    ax.scatter(product_share_80, 80, color=LOSS_RED, s=80, zorder=5)
    ax.set_title(
        f"80% of Sales Comes from {product_share_80:.1f}% of Product ID–Name Combinations",
        fontsize=13, fontweight="bold"
    )
    ax.set_xlabel("Cumulative Share of Product ID–Name Combinations (%)")
    ax.set_ylabel("Cumulative Share of Sales (%)")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 105)
    ax.text(
        0.02, 0.04,
        f"Catalogue basis: {total_combinations:,} ID–name combinations "
        f"from {unique_ids:,} unique Product IDs",
        transform=ax.transAxes, fontsize=9
    )
    ax.legend(loc="upper left")
    ax.grid(alpha=0.25)
    path = save_fig(fig, output_dir, "chart5_product_pareto.png")
    print(f"ID-name combinations required for 80% of sales: {products_for_80}")
    print(f"Share of combinations: {product_share_80:.2f}%")
    print(f"Unique Product IDs represented: {unique_ids:,}")
    return path
