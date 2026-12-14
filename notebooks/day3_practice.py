
import pandas as pd

# =====================================
# LOAD DATASET
# =====================================

df = pd.read_csv(
    r"D:\Projects\xai-business-decision-platform\data\raw\Sample - Superstore.csv",
    encoding="latin-1"
)

print("DATASET LOADED SUCCESSFULLY")
print("================================")

# =====================================
# TASK 1: EXPLORE DATASET
# =====================================

print("\nTASK 1: DATASET EXPLORATION")

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())

# =====================================
# TASK 2: RECREATE DAY 2
# =====================================

print("\nTASK 2: DAY 2 RECREATION")

# Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()

print("\nSales by Region:")
print(region_sales.round(2))

# Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()

print("\nProfit by Category:")
print(category_profit.round(2))

# Sales and Profit by Category
category_summary = df.groupby("Category")[["Sales", "Profit"]].sum()

# Calculate profit margin
category_summary["Margin"] = (
    category_summary["Profit"] / category_summary["Sales"]
) * 100

print("\nCategory Sales, Profit and Margin:")
print(category_summary.round(2))

# Count negative-profit rows
negative_rows = df[df["Profit"] < 0]

print("\nNegative Profit Rows:")
print(len(negative_rows))

# Verify Day 2 results
print("\nVerification:")
print("Total rows:", len(df))
print("Negative profit rows:", len(negative_rows))

# =====================================
# TASK 3: TOP PERFORMERS
# =====================================

print("\nTASK 3: TOP PERFORMERS")

# Top 10 products by Sales
top_sales = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Sales:")
print(top_sales.round(2))

# Top 10 products by Profit
top_profit = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Profit:")
print(top_profit.round(2))

# 10 worst products by Profit
worst_products = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values(ascending=True)
    .head(10)
)

print("\n10 Worst Products by Profit:")
print(worst_products.round(2))

# Find overlap between top-sales and top-profit lists
sales_products = set(top_sales.index)
profit_products = set(top_profit.index)

overlap = sales_products.intersection(profit_products)

print("\nProducts Appearing in Both Lists:")
print(overlap)

print("Number of overlapping products:", len(overlap))

# =====================================
# TASK 4: SUB-CATEGORY ANALYSIS
# =====================================

print("\nTASK 4: SUB-CATEGORY ANALYSIS")

subcategory_summary = (
    df.groupby("Sub-Category")[["Sales", "Profit"]]
    .sum()
)

subcategory_summary["Margin"] = (
    subcategory_summary["Profit"] /
    subcategory_summary["Sales"]
) * 100

# Sort by margin
subcategory_summary = subcategory_summary.sort_values(
    "Margin",
    ascending=False
)

print("\nSub-Category Sales, Profit and Margin:")
print(subcategory_summary.round(2))

# Find sub-categories losing money overall
loss_subcategories = subcategory_summary[
    subcategory_summary["Profit"] < 0
]

print("\nSub-Categories Losing Money:")
print(loss_subcategories.round(2))

# =====================================
# TASK 5: DATE ANALYSIS
# =====================================

print("\nTASK 5: DATE ANALYSIS")

# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="raise"
)

print("\nDate Conversion Successful!")
print("Date Type:", df["Order Date"].dtype)

# Extract Year
df["Year"] = df["Order Date"].dt.year

print("\nSales by Year:")
yearly_sales = df.groupby("Year")["Sales"].sum()

print(yearly_sales.round(2))

print("\nDAY 3 ANALYSIS COMPLETED!")


