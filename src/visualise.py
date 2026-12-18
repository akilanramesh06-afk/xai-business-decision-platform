
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


LOSS_RED = "#C0392B"
NEUTRAL = "#7F8C8D"



def plot_discount_loss_rate(discount_analysis, output_dir):
    """
    Plot transaction loss rate across discount bands.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Create figure and axes first
    fig, ax = plt.subplots(figsize=(9, 5))

    colors = [
        NEUTRAL if str(band) in ["None", "Low"] else LOSS_RED
        for band in discount_analysis["Discount_Band"]
    ]

    bars = ax.bar(
        discount_analysis["Discount_Band"].astype(str),
        discount_analysis["Loss_Rate"],
        color=colors,
        width=0.6
    )

    ax.bar_label(
        bars,
        labels=[
            f"{value:.1f}%"
            for value in discount_analysis["Loss_Rate"]
        ],
        padding=4
    )

    # Set title after creating ax
    ax.set_title(
        "Higher Discounts Are Associated with Higher Transaction Loss Rates",
        fontsize=13,
        fontweight="bold"
    )

    ax.set_xlabel("Discount Band")
    ax.set_ylabel("Loss Rate (%)")
    ax.set_ylim(0, 115)

    fig.tight_layout()

    output_path = output_dir / "chart1_discount_loss_rate.png"

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    return output_path


def plot_subcategory_discount_loss(subcategory_analysis, output_dir):
    """
    Plot loss rates by discount band for selected sub-categories.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    discount_order = ["None", "Low", "Mid", "High"]

    fig, ax = plt.subplots(figsize=(11, 6))

    sns.barplot(
        data=subcategory_analysis,
        x="Sub-Category",
        y="Loss_Rate",
        hue="Discount_Band",
        hue_order=discount_order,
        palette={
            "None": NEUTRAL,
            "Low": "#AAB2B4",
            "Mid": "#D97941",
            "High": LOSS_RED
        },
        ax=ax
    )

    ax.set_title(
        "Higher Discounts Are Associated with Losses Across Selected Sub-Categories",
        fontsize=13,
        fontweight="bold"
    )

    ax.set_xlabel("Sub-Category")
    ax.set_ylabel("Loss Rate (%)")
    ax.set_ylim(0, 115)
    ax.legend(title="Discount Band")

    fig.tight_layout()

    output_path = output_dir / "chart1b_subcategory_discount_loss.png"

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    return output_path

def plot_sales_seasonality(monthly_sales, output_dir):
    """
    Plot monthly sales trends across multiple years.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(13, 6))

    sns.lineplot(
        data=monthly_sales,
        x="Month",
        y="Sales",
        hue="Year",
        marker="o",
        linewidth=2.5,
        palette="tab10",
        ax=ax
    )

    # Highlight November and December
    for month in [11, 12]:
        ax.axvspan(
            month - 0.4,
            month + 0.4,
            color="#F4D03F",
            alpha=0.12
        )

    ax.set_title(
        "Sales Consistently Peak Towards the End of the Year",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales (USD)")

    ax.set_xticks(range(1, 13))
    ax.set_xticklabels([
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ])

    ax.legend(title="Year")
    ax.grid(alpha=0.3)

    fig.tight_layout()

    output_path = output_dir / "chart2_sales_seasonality.png"

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    return output_path

def plot_subcategory_profitability(subcategory_profit, output_dir):
    """
    Plot profit margins by sub-category.
    Loss-making sub-categories are highlighted in red.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    subcategory_profit = subcategory_profit.sort_values(
        "Profit_Margin",
        ascending=True
    )

    margins = subcategory_profit["Profit_Margin"]

    colors = [
        LOSS_RED if margin < 0 else NEUTRAL
        for margin in margins
    ]

    fig, ax = plt.subplots(figsize=(12, 8))

    bars = ax.barh(
        subcategory_profit.index,
        margins,
        color=colors
    )

    ax.axvline(
        x=0,
        color="black",
        linewidth=1.2
    )

    for bar, value in zip(bars, margins):
        offset = 0.5 if value >= 0 else -0.5
        alignment = "left" if value >= 0 else "right"

        ax.text(
            value + offset,
            bar.get_y() + bar.get_height() / 2,
            f"{value:.2f}%",
            va="center",
            ha=alignment,
            fontsize=9
        )

    ax.set_title(
        "Tables, Bookcases and Supplies Generate Negative Profit Margins",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel("Profit Margin (%)")
    ax.set_ylabel("Sub-Category")

    ax.grid(axis="x", alpha=0.3)
    ax.grid(axis="y", visible=False)

    fig.tight_layout()

    output_path = (
        output_dir / "chart3_subcategory_profitability.png"
    )

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    return output_path

def plot_central_state_profitability(central_states, output_dir):
    """
    Plot Central region state-level profit margins.
    Highlight Illinois and Texas.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    central_states = central_states.sort_values(
        "Profit_Margin",
        ascending=True
    )

    colors = [
        LOSS_RED if state in ["Illinois", "Texas"] else NEUTRAL
        for state in central_states.index
    ]

    fig, ax = plt.subplots(figsize=(12, 8))

    bars = ax.barh(
        central_states.index,
        central_states["Profit_Margin"],
        color=colors
    )

    ax.axvline(0, color="black", linewidth=1.2)

    for bar, margin in zip(bars, central_states["Profit_Margin"]):
        if margin >= 0:
            ax.text(
                margin + 0.4,
                bar.get_y() + bar.get_height() / 2,
                f"{margin:.1f}%",
                va="center",
                ha="left",
                fontsize=9
            )
        else:
            ax.text(
                margin / 2,
                bar.get_y() + bar.get_height() / 2,
                f"{margin:.1f}%",
                va="center",
                ha="center",
                color="white",
                fontweight="bold",
                fontsize=9
            )

    ax.set_title(
        "Illinois and Texas Drive the Central Region's Profitability Problem",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel("Profit Margin (%)")
    ax.set_ylabel("Central Region State")
    ax.set_xlim(-19, 42)

    illinois_discount = central_states.loc[
        "Illinois", "Average_Discount"
    ]

    texas_discount = central_states.loc[
        "Texas", "Average_Discount"
    ]

    ax.text(
        0.02,
        -0.12,
        f"Average discount: Illinois {illinois_discount:.0%} | "
        f"Texas {texas_discount:.0%}",
        transform=ax.transAxes,
        fontsize=10
    )

    ax.grid(axis="x", alpha=0.3)
    ax.grid(axis="y", visible=False)

    fig.tight_layout()

    output_path = (
        output_dir / "chart4_central_state_profitability.png"
    )

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    return output_path


def plot_product_pareto(sorted_sales, output_dir):
    """
    Plot cumulative sales contribution by product.
    Marks the number of products required to reach 80% of sales.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    sorted_sales = sorted_sales.copy()

    # Sort products from highest to lowest sales
    sorted_sales = sorted_sales.sort_values(
        "Sales",
        ascending=False
    ).reset_index(drop=True)

    # Calculate cumulative sales share
    sorted_sales["Cumulative_Sales_Share"] = (
        sorted_sales["Sales"].cumsum()
        / sorted_sales["Sales"].sum()
    ) * 100

    # Calculate cumulative product share
    sorted_sales["Product_Share"] = (
        np.arange(1, len(sorted_sales) + 1)
        / len(sorted_sales)
    ) * 100

    # Find products needed to reach 80% of sales
    products_for_80 = (
        sorted_sales["Cumulative_Sales_Share"]
        .ge(80)
        .to_numpy()
        .argmax() + 1
    )

    product_share_80 = (
        products_for_80 / len(sorted_sales)
    ) * 100

    fig, ax = plt.subplots(figsize=(11, 6))

    ax.plot(
        sorted_sales["Product_Share"],
        sorted_sales["Cumulative_Sales_Share"],
        linewidth=2.5,
        color="#2874A6"
    )

    ax.axhline(
        80,
        color=LOSS_RED,
        linestyle="--",
        label="80% of total sales"
    )

    ax.axvline(
        product_share_80,
        color=NEUTRAL,
        linestyle="--",
        label=f"{products_for_80} products ({product_share_80:.1f}%)"
    )

    ax.scatter(
        product_share_80,
        80,
        color=LOSS_RED,
        s=80,
        zorder=5
    )

    ax.set_title(
        "A Small Share of Products Generates 80% of Total Sales",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel("Cumulative Share of Products (%)")
    ax.set_ylabel("Cumulative Share of Sales (%)")

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 105)

    ax.legend()
    ax.grid(alpha=0.3)

    fig.tight_layout()

    output_path = output_dir / "chart5_product_pareto.png"

    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    print(f"Products required for 80% of sales: {products_for_80}")
    print(f"Product share: {product_share_80:.2f}%")

    return output_path

