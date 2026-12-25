
import pandas as pd


def build_monthly_panel(df):
    """
    Build a complete monthly sales panel for every
    Region × Category combination.

    Returns:
        DataFrame with MonthDate, Region, Category and Sales.
    """

    required_columns = ["Order Date", "Region", "Category", "Sales"]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()
    data["Order Date"] = pd.to_datetime(data["Order Date"])

    data["MonthDate"] = (
        data["Order Date"].dt.to_period("M").dt.to_timestamp()
    )

    monthly_panel = (
        data.groupby(
            ["MonthDate", "Region", "Category"],
            as_index=False
        )["Sales"].sum()
    )

    all_months = pd.date_range(
        start=data["MonthDate"].min(),
        end=data["MonthDate"].max(),
        freq="MS"
    )

    all_combinations = pd.MultiIndex.from_product(
        [
            all_months,
            sorted(data["Region"].unique()),
            sorted(data["Category"].unique())
        ],
        names=["MonthDate", "Region", "Category"]
    )

    monthly_panel = (
        monthly_panel
        .set_index(["MonthDate", "Region", "Category"])
        .reindex(all_combinations, fill_value=0)
        .reset_index()
    )

    return monthly_panel.sort_values(
        ["Region", "Category", "MonthDate"]
    ).reset_index(drop=True)


def add_features(panel):
    """
    Add calendar, trend, previous-month and seasonal-naive features.

    Same-month Profit, Quantity and Discount are not used because
    they would not be known when forecasting the upcoming month.
    """

    panel = panel.copy()

    panel["MonthDate"] = pd.to_datetime(panel["MonthDate"])

    panel = panel.sort_values(
        ["Region", "Category", "MonthDate"]
    ).reset_index(drop=True)

    panel["Month"] = panel["MonthDate"].dt.month

    panel["t"] = (
        (panel["MonthDate"].dt.year - 2014) * 12
        + panel["MonthDate"].dt.month - 1
    )

    panel["prev_month_sales"] = (
        panel.groupby(["Region", "Category"])["Sales"].shift(1)
    )

    panel["seasonal_naive_sales"] = (
        panel.groupby(["Region", "Category"])["Sales"].shift(12)
    )

    return panel


def time_split(panel, cutoff):
    """
    Split the panel chronologically.

    Rows without previous-month sales are removed.
    Training data contains dates before cutoff.
    Testing data contains dates on or after cutoff.

    Returns:
        train, test
    """

    panel = panel.dropna(
        subset=["prev_month_sales"]
    ).copy()

    cutoff = pd.Timestamp(cutoff)

    train = panel[panel["MonthDate"] < cutoff].copy()
    test = panel[panel["MonthDate"] >= cutoff].copy()

    if train.empty or test.empty:
        raise ValueError("Training or testing dataset is empty.")

    if train["MonthDate"].max() >= test["MonthDate"].min():
        raise ValueError("Time split validation failed.")

    return train, test

def build_training_matrix(panel):
    """
    Build the model feature matrix and target variable.

    Uses the same feature structure as the selected
    Version 2 Linear Regression model.
    """

    import pandas as pd

    data = panel.copy()

    # Create month number if it is not already present.
    if "Month" not in data.columns:
        data["Month"] = pd.to_datetime(
            data["MonthDate"]
        ).dt.month

    # Select numerical features.
    X = data[["t", "prev_month_sales"]].copy()

    # One-hot encode categorical variables.
    categorical = pd.get_dummies(
        data[["Region", "Category", "Month"]],
        columns=["Region", "Category", "Month"],
        drop_first=True,
        dtype=int
    )

    # Combine all features.
    X = pd.concat([X, categorical], axis=1)

    # Target variable.
    y = data["Sales"].copy()

    return X, y
