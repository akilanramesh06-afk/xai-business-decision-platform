import pandas as pd
from .discount_bands import add_discount_band

def _calculate_metrics(df, group_columns):
    """Calculate common business metrics for each group."""

    result = (
        df.groupby(group_columns, observed=True)
        .agg(
            sales=("Sales", "sum"),
            profit=("Profit", "sum"),
            orders=("Order ID", "nunique"),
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
    """Metrics grouped by the shared discount-band definitions."""

    data = add_discount_band(df)

    result = _calculate_metrics(data, ["Discount_Band"])

    loss_rates = (
        data.groupby("Discount_Band", observed=True)["Is_Loss"]
        .mean()
        .mul(100)
        .reset_index(name="loss_rate_pct")
    )

    return result.merge(
        loss_rates,
        on="Discount_Band",
        how="left"
    )

def region_category_metrics(df):
    """Metrics grouped by region and category."""
    return _calculate_metrics(df, ["Region", "Category"])
def region_metrics(df):
    """Metrics grouped by region."""
    return _calculate_metrics(df, ["Region"])

def category_metrics(df):
    """Metrics grouped by category."""
    return _calculate_metrics(df, ["Category"])

def summary_kpis(df):
    """Headline KPIs, using the same formulas as the original dashboard."""
    sales = df["Sales"].sum()
    profit = df["Profit"].sum()
    return {
        "sales": sales,
        "profit": profit,
        "margin_pct": profit / sales * 100 if sales != 0 else 0,
        "loss_rate_pct": df["Is_Loss"].mean() * 100 if len(df) else 0,
    }