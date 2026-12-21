
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text


# --------------------------------------------------
# 1. FIND PROJECT ROOT
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

CLEAN_FILE = ROOT / "data" / "clean" / "superstore_clean.csv"

load_dotenv(ROOT / ".env")
required_variables = ["DB_USER", "DB_PASSWORD", "DB_NAME"]

missing_variables = [
    variable
    for variable in required_variables
    if not os.getenv(variable)
]

if missing_variables:
    raise ValueError(
        f"Missing environment variables in .env: {missing_variables}"
    )


# --------------------------------------------------
# 2. READ CLEANED DATASET
# --------------------------------------------------

print("Loading cleaned dataset...")

df = pd.read_csv(
    CLEAN_FILE,
    encoding="utf-8-sig",
    dtype={"Postal Code": "string"}
)

print("Dataset shape:", df.shape)


# --------------------------------------------------
# 3. REMOVE REDUNDANT COLUMN
# --------------------------------------------------

df = df.drop(columns=["Order_Month"], errors="ignore")


# --------------------------------------------------
# 4. RENAME COLUMNS TO SNAKE_CASE
# --------------------------------------------------

column_mapping = {
    "Row ID": "row_id",
    "Order ID": "order_id",
    "Order Date": "order_date",
    "Ship Date": "ship_date",
    "Ship Mode": "ship_mode",
    "Customer ID": "customer_id",
    "Customer Name": "customer_name",
    "Segment": "segment",
    "Country": "country",
    "City": "city",
    "State": "state",
    "Postal Code": "postal_code",
    "Region": "region",
    "Product ID": "product_id",
    "Category": "category",
    "Sub-Category": "sub_category",
    "Product Name": "product_name",
    "Sales": "sales",
    "Quantity": "quantity",
    "Discount": "discount",
    "Profit": "profit",
    "Year": "order_year",
    "Month": "order_month_number",
    "Month_Name": "month_name",
    "Order_Month_Date": "order_month_date",
    "Shipping_Days": "shipping_days",
    "Is_Loss": "is_loss",
    "Is_Extreme_Value": "is_extreme_value"
}

df = df.drop(columns=["Order_Month"], errors="ignore")

missing_columns = set(column_mapping) - set(df.columns)

if missing_columns:
    raise ValueError(f"Missing expected columns: {sorted(missing_columns)}")

df = df.rename(columns=column_mapping)


# --------------------------------------------------
# 5. CLEAN DATA TYPES
# --------------------------------------------------

# Convert dates
date_columns = [
    "order_date",
    "ship_date",
    "order_month_date"
]

for column in date_columns:
    df[column] = pd.to_datetime(
        df[column],
        errors="raise"
    ).dt.date


# Preserve postal codes as five-character strings.
# This also restores leading zeros if they were lost.
df["postal_code"] = (
    df["postal_code"]
    .str.replace(r"\.0$", "", regex=True)
    .str.zfill(5)
)


# Convert Boolean columns to 0 and 1
flag_columns = [
    "is_loss",
    "is_extreme_value"
]

for column in flag_columns:
    df[column] = df[column].astype("int8")


# --------------------------------------------------
# 6. CONNECT TO MYSQL
# --------------------------------------------------

print("Connecting to MySQL...")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(
    connection_url,
    connect_args={"charset": "utf8mb4"}
)


# --------------------------------------------------
# 7. IMPORT DATA
# --------------------------------------------------

print("Importing records into MySQL...")

with engine.begin() as connection:
    existing_count = connection.execute(
        text("SELECT COUNT(*) FROM sales")
    ).scalar()

    if existing_count > 0:
        print(f"Database already contains {existing_count} records.")
        print("Import skipped to prevent duplicate records.")
        print("Run SQL analysis queries instead.")
        engine.dispose()
        raise SystemExit(0)

    df.to_sql(
        name="sales",
        con=connection,
        if_exists="append",
        index=False,
        chunksize=1000,
        method="multi"
    )


# --------------------------------------------------
# 8. VERIFY IMPORT
# --------------------------------------------------

with engine.connect() as connection:
    total_rows = connection.execute(
        text("SELECT COUNT(*) FROM sales")
    ).scalar()

print("Import completed successfully!")
print("Rows imported:", total_rows)

engine.dispose()
