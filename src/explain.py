
def group_shap_contributions(shap_row, feature_names):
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
            group = "Region"
        elif feature.startswith("Category_"):
            group = "Category"
        elif feature.startswith("Month_"):
            group = "Month"
        elif feature == "t":
            group = "Time Trend"
        elif feature == "prev_month_sales":
            group = "Previous Month Sales"
        else:
            raise ValueError(f"Unknown feature: {feature}")

        grouped[group] += float(value)

    return grouped


def explain_prediction(shap_row, base_value, feature_names):
    grouped = group_shap_contributions(shap_row, feature_names)

    raw_forecast = float(base_value) + sum(grouped.values())
    displayed_forecast = max(raw_forecast, 0.0)

    def money(value):
        if value < 0:
            return f"-${abs(value):,.2f}"
        return f"+${value:,.2f}"

    lines = [
        f"Model output: {money(raw_forecast).replace('+', '')}.",
        f"Displayed forecast: ${displayed_forecast:,.2f}.",
        f"SHAP baseline (average training prediction): ${base_value:,.2f}.",
        "Grouped contributions:"
    ]

    for group, contribution in grouped.items():
        lines.append(f"- {group}: {money(contribution)}")

    if raw_forecast < 0:
        lines.append(
            f"The raw model output was negative ({money(raw_forecast)}); "
            f"the displayed forecast is clipped to $0.00."
        )

    return "\n".join(lines)
