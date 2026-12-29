
import pandas as pd


def _record(rule_id, level, entity, evidence, recommendation,
            severity, caveat):
    return {
        "rule_id": rule_id,
        "level": level,
        "entity": entity,
        "evidence": evidence,
        "recommendation": recommendation,
        "severity": severity,
        "caveat": caveat
    }


def rule_r1_loss_subcategory(metrics, cfg):
    threshold = cfg["r1_min_sales"]
    flagged = metrics[
        (metrics["margin_pct"] < 0) &
        (metrics["sales"] >= threshold)
    ]

    records = []

    for _, row in flagged.iterrows():
        records.append(_record(
            "R1",
            "Sub-Category",
            row["Sub-Category"],
            f"Sales ${row['sales']:,.2f}; "
            f"profit margin {row['margin_pct']:.2f}%.",
            "Review pricing, costs, discounts and product mix.",
            "High",
            "Historical profitability does not guarantee future performance."
        ))

    return records


def rule_r2_discount_exposure(metrics, cfg):
    threshold = cfg["r2_loss_rate_pct"]
    flagged = metrics[
        metrics["loss_rate_pct"] > threshold
    ]

    records = []

    for _, row in flagged.iterrows():
        records.append(_record(
            "R2",
            "Discount Band",
            str(row["Discount_Band"]),
            f"Loss rate {row['loss_rate_pct']:.2f}%; "
            f"average discount {row['average_discount']:.2%}.",
            "Require management approval for discounts in this band.",
            "High",
            "Association between discount bands and losses does not establish causation."
        ))

    return records


def rule_r3_unprofitable_state(metrics, cfg):
    threshold = cfg["r3_min_sales"]
    flagged = metrics[
        (metrics["margin_pct"] < 0) &
        (metrics["sales"] >= threshold)
    ]

    records = []

    for _, row in flagged.iterrows():
        records.append(_record(
            "R3",
            "State",
            row["State"],
            f"Sales ${row['sales']:,.2f}; "
            f"profit margin {row['margin_pct']:.2f}%.",
            "Review discounting strategy and product mix in this state.",
            "High",
            "State-level results can hide differences between individual products."
        ))

    return records


def rule_r4_high_revenue_low_profit(metrics, cfg):
    median_sales = metrics["sales"].median()
    low_margin = cfg["r4_low_margin_pct"]

    flagged = metrics[
        (metrics["sales"] > median_sales)
        & (metrics["margin_pct"] >= 0)
        & (metrics["margin_pct"] < low_margin)
    ]

    records = []

    for _, row in flagged.iterrows():
        records.append(
            _record(
                "R4",
                "Sub-Category",
                row["Sub-Category"],
                (
                    f"Sales ${row['sales']:,.2f}; "
                    f"profit margin {row['margin_pct']:.2f}%; "
                    f"median subcategory sales ${median_sales:,.2f}."
                ),
                "Investigate costs, pricing, discounting and product mix.",
                "Medium",
                "Low positive margin is a signal for investigation, not proof of a specific cause."
            )
        )

    return records


def run_all_rules(metrics, cfg):
    records = []

    records.extend(
        rule_r1_loss_subcategory(metrics["subcategory"], cfg)
    )
    records.extend(
        rule_r2_discount_exposure(metrics["discount"], cfg)
    )
    records.extend(
        rule_r3_unprofitable_state(metrics["state"], cfg)
    )
    records.extend(
        rule_r4_high_revenue_low_profit(metrics["subcategory"], cfg)
    )
    records.extend(
        rule_r5_forecast_change(metrics["forecast"], cfg)
    )

    columns = [
        "rule_id",
        "level",
        "entity",
        "evidence",
        "recommendation",
        "severity",
        "caveat"
    ]

    return pd.DataFrame(records, columns=columns)

def rule_r5_forecast_change(forecast_metrics, cfg):
    """
    Flag significant forecast changes against the
    same month in the previous year.
    """

    if forecast_metrics.empty:
        return []

    threshold = cfg["r5_change_pct"]
    row = forecast_metrics.iloc[0]

    change = float(row["change_vs_last_year_pct"])

    if abs(change) <= threshold:
        return []

    forecast_month = pd.Timestamp(row["forecast_month"])
    direction = "decline" if change < 0 else "growth"

    return [
        _record(
            "R5",
            "Total",
            forecast_month.strftime("%B %Y"),
            (
                f"Forecast: ${row['forecast_sales']:,.2f}; "
                f"last-year sales: ${row['last_year_sales']:,.2f}; "
                f"change: {change:.2f}%"
            ),
            (
                "Investigate demand, product mix and regional trends "
                "before changing inventory or pricing decisions."
            ),
            "High" if change < 0 else "Medium",
            (
                f"Forecast indicates a significant {direction}. "
                "The trailing three-month comparison is contextual "
                "because it may reflect seasonality."
            )
        )
    ]