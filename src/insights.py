
from src.metrics import (
    category_metrics,
    region_metrics,
    subcategory_metrics,
    discount_band_metrics,
)


def _format_money(value):
    """Format a monetary value consistently."""
    return f"-${abs(value):,.2f}" if value < 0 else f"${value:,.2f}"


def build_insights(data):
    """Generate formatted business insights from the supplied dataset."""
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
                f'{_format_money(best_region["sales"])}.',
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
