
import pandas as pd

def _calculate_metrics(df, group_columns):
    """Calculate common business metrics for each group."""

    result = (
        df.groupby(group_columns, observed=True)
        .agg(
            sales=("Sales", "sum"),
            profit=("Profit", "sum"),
            transactions=("Order ID", "nunique"),
            average_discount=("Discount", "mean")
        )
        .reset_index()
    )

    result["margin_pct"] = (
        result["profit"] / result["sales"].replace(0, pd.NA)
    ) * 100

    return result

def subcategory_metrics(df):
    """Metrics grouped by product sub-category."""
    return _calculate_metrics(df, ["Sub-Category"])

def state_metrics(df):
    """Metrics grouped by state."""
    return _calculate_metrics(df, ["State"])

def discount_band_metrics(df):
    """Metrics grouped by discount band."""

    data = df.copy()

    conditions = [
        data["Discount"] == 0,
        (data["Discount"] > 0) & (data["Discount"] <= 0.2),
        (data["Discount"] > 0.2) & (data["Discount"] < 0.5),
        data["Discount"] >= 0.5
    ]

    labels = ["None", "Low", "Mid", "High"]

    data["Discount_Band"] = pd.cut(
        data["Discount"],
        bins=[-0.001, 0, 0.2, 0.4999, 1],
        labels=labels
    )

    result = _calculate_metrics(data, ["Discount_Band"])

    loss_rates = (
        data.groupby("Discount_Band", observed=True)["Is_Loss"]
        .mean()
        .mul(100)
        .reset_index(name="loss_rate_pct")
    )

    return result.merge(loss_rates, on="Discount_Band", how="left")

def region_category_metrics(df):
    """Metrics grouped by region and category."""
    return _calculate_metrics(df, ["Region", "Category"])