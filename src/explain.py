
def group_shap_contributions(shap_row, feature_names):
    """
    Combine individual SHAP contributions into five business groups.
    """

    values = shap_row.values if hasattr(shap_row, "values") else shap_row

    contributions = dict(zip(feature_names, values))

    grouped = {
        "Region": 0.0,
        "Category": 0.0,
        "Month": 0.0,
        "Time Trend": 0.0,
        "Previous Month Sales": 0.0
    }

    for feature, value in contributions.items():

        if feature.startswith("Region_"):
            grouped["Region"] += float(value)

        elif feature.startswith("Category_"):
            grouped["Category"] += float(value)

        elif feature.startswith("Month_"):
            grouped["Month"] += float(value)

        elif feature == "t":
            grouped["Time Trend"] += float(value)

        elif feature == "prev_month_sales":
            grouped["Previous Month Sales"] += float(value)

    return grouped


def explain_prediction(shap_row, base_value, feature_names, top_k=3):
    """
    Generate a plain-language explanation of a model prediction.

    Returns:
        str: Forecast, base value, major upward and downward
             drivers, and the remaining contribution.
    """

    if top_k < 1:
        raise ValueError("top_k must be at least 1")

    grouped = group_shap_contributions(
        shap_row,
        feature_names
    )

    # Separate positive and negative contributions.
    upward = sorted(
        [(name, value) for name, value in grouped.items() if value > 0],
        key=lambda item: item[1],
        reverse=True
    )

    downward = sorted(
        [(name, value) for name, value in grouped.items() if value < 0],
        key=lambda item: item[1]
    )

    # Select the strongest drivers.
    top_upward = upward[:top_k]
    top_downward = downward[:top_k]

    # Calculate all contributions shown individually.
    displayed_total = (
        sum(value for _, value in top_upward)
        + sum(value for _, value in top_downward)
    )

    # Preserve all remaining contributions.
    total_contribution = sum(grouped.values())
    other_contribution = total_contribution - displayed_total

    # Raw prediction before any deployment clipping.
    forecast = base_value + total_contribution

    def format_drivers(drivers):
        if not drivers:
            return "None"

        return ", ".join(
            f"{name} ({value:+,.2f})"
            for name, value in drivers
        )

    explanation = (
        f"Forecast: ${forecast:,.2f}. "
        f"Typical month for this model: ${base_value:,.2f}. "
        f"Biggest upward drivers: {format_drivers(top_upward)}. "
        f"Biggest downward drivers: {format_drivers(top_downward)}. "
        f"Other factors: {other_contribution:+,.2f}."
    )

    return explanation
