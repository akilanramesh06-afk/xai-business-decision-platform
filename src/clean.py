import pandas as pd
from pathlib import Path


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

# clean.py is inside src/, so its parent folder is the project root.
ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = ROOT / "data" / "raw" / "Sample - Superstore.csv"
CLEAN_DIR = ROOT / "data" / "clean"
CLEAN_PATH = CLEAN_DIR / "superstore_clean.csv"


# --------------------------------------------------
# LOAD RAW DATA
# --------------------------------------------------

def load_raw(path=RAW_PATH):
    """Load the original Superstore dataset."""

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}\n"
            "Check that Sample - Superstore.csv is inside data/raw/."
        )

    return pd.read_csv(
        path,
        dtype={"Postal Code": "string"},
        encoding="cp1252"
    )


# --------------------------------------------------
# IQR HELPERS
# --------------------------------------------------

def iqr_bounds(series):
    """Return the lower and upper IQR fences for a numeric Series."""

    q1, q3 = series.quantile([0.25, 0.75])
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    return lower, upper


def iqr_outliers(df, column):
    """Return rows whose selected column falls outside its IQR fences."""

    if column not in df.columns:
        raise KeyError(f"Column not found: {column}")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise TypeError(f"Column must be numeric: {column}")

    lower, upper = iqr_bounds(df[column])

    return df.loc[
        (df[column] < lower) | (df[column] > upper)
    ].copy()


# --------------------------------------------------
# DATA VALIDATION
# --------------------------------------------------

def validate(df):
    """
    Return a dictionary containing violation counts for the
    five notebook business rules and the Order ID length rule.

    Expected Superstore Order ID format: XX-YYYY-NNNNNN (14 characters).
    """

    required_columns = [
        "Order Date",
        "Ship Date",
        "Sales",
        "Quantity",
        "Discount",
        "Profit",
        "Order ID",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise KeyError(
            "Cannot validate dataset. Missing columns: "
            + ", ".join(missing_columns)
        )

    order_id_lengths = df["Order ID"].astype("string").str.len()

    return {
        "Ship Date < Order Date":
            int((df["Ship Date"] < df["Order Date"]).sum()),

        "Sales <= 0":
            int((df["Sales"] <= 0).sum()),

        "Quantity <= 0":
            int((df["Quantity"] <= 0).sum()),

        "Discount < 0 or > 1":
            int(((df["Discount"] < 0) | (df["Discount"] > 1)).sum()),

        "Profit > Sales":
            int((df["Profit"] > df["Sales"]).sum()),

        "Order ID length != 14":
            int((order_id_lengths != 14).sum()),
    }


# --------------------------------------------------
# CLEAN AND TRANSFORM DATA
# --------------------------------------------------

def clean_data(df):
    """Clean and transform the Superstore dataset."""

    df = df.copy()

    # Clean text columns
    text_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns

    for col in text_columns:
        df[col] = df[col].str.strip()

    # Clean and standardize Postal Code
    df["Postal Code"] = df["Postal Code"].str.zfill(5)

    # Convert date columns
    for col in ["Order Date", "Ship Date"]:
        df[col] = pd.to_datetime(
            df[col],
            format="%m/%d/%Y",
            errors="coerce"
        )

    # Do not silently continue if date parsing failed
    bad_dates = df[["Order Date", "Ship Date"]].isna().sum().sum()

    if bad_dates:
        raise ValueError(f"{bad_dates} dates failed to parse")

    # Create analytical date columns
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month
    df["Month_Name"] = df["Order Date"].dt.month_name()

    # Text version for display and grouping
    df["Order_Month"] = df["Order Date"].dt.strftime("%Y-%m")

    # Actual month-start datetime for modelling
    df["Order_Month_Date"] = (
        df["Order Date"].dt.to_period("M").dt.to_timestamp()
    )

    # Calculate shipping duration in days
    df["Shipping_Days"] = (
        df["Ship Date"] - df["Order Date"]
    ).dt.days

    # Identify loss-making records
    df["Is_Loss"] = df["Profit"] < 0

    # Detect statistically extreme values using the shared IQR helper.
    # Extreme values are not necessarily errors.
    extreme_value_flags = []

    for col in ["Sales", "Profit"]:
        lower, upper = iqr_bounds(df[col])
        extreme_value_flags.append(
            (df[col] < lower) | (df[col] > upper)
        )

    df["Is_Extreme_Value"] = (
        extreme_value_flags[0] | extreme_value_flags[1]
    )

    return df


# --------------------------------------------------
# SAVE CLEANED DATA
# --------------------------------------------------

def save_clean(df, path=CLEAN_PATH):
    """Save the cleaned dataset as a CSV file."""

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False, encoding="utf-8-sig")

    print(f"Cleaned dataset saved to: {path}")


# --------------------------------------------------
# MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    print("Loading raw dataset...")
    data = load_raw()

    print("Dataset loaded successfully!")
    print("Original shape:", data.shape)

    print("\nCleaning and transforming dataset...")
    cleaned = clean_data(data)

    print("\nData validation results:")
    validation_results = validate(cleaned)

    for rule, violation_count in validation_results.items():
        print(f"{rule}: {violation_count}")

    total_violations = sum(validation_results.values())
    print("Total validation violations:", total_violations)

    print("\nShipping Days Summary:")
    print(cleaned["Shipping_Days"].describe())

    print("\nShipping Days Value Counts:")
    print(cleaned["Shipping_Days"].value_counts().sort_index())

    print("\nShipping Days minimum:", cleaned["Shipping_Days"].min())
    print("Shipping Days maximum:", cleaned["Shipping_Days"].max())

    print("\nExtreme value summary:")
    print("Statistically extreme rows:", cleaned["Is_Extreme_Value"].sum())
    print(
        "Share of dataset (%):",
        round(cleaned["Is_Extreme_Value"].mean() * 100, 2)
    )

    save_clean(cleaned)

    print("\nCleaning completed!")
    print("Final shape:", cleaned.shape)
