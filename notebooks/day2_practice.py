
import csv

# TASK 1: Calculate total sales using a loop
def total_sales(rows):
    total = 0

    for value in rows:
        total += value

    return total


# TASK 2: Find values above a given limit
def above_threshold(rows, limit):
    result = []

    for value in rows:
        if value > limit:
            result.append(value)

    return result


# TASK 3: Read CSV using DictReader
file_path = "data/raw/Sample - Superstore.csv"

with open(file_path, "r", encoding="latin-1") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("Total rows loaded:", len(rows))


# TASK 4: Calculate total sales per region
region_totals = {}

for row in rows:
    region = row["Region"]
    sales = float(row["Sales"])

    if region not in region_totals:
        region_totals[region] = 0

    region_totals[region] += sales
    

print("\nSales by Region:")
for region, total in region_totals.items():
    print(f"{region}: {total:,.2f}")


# TASK 5: Find the region with highest sales
def top_region(region_totals):
    return max(region_totals, key=region_totals.get)


print("\nTop Region:", top_region(region_totals))


# TASK 6: Calculate profit per category
category_profits = {}

for row in rows:
    category = row["Category"]
    profit = float(row["Profit"])

    if category not in category_profits:
        category_profits[category] = 0

    category_profits[category] += profit

# Calculate sales and profit per category
category_sales = {}
category_profits = {}

for row in rows:
    category = row["Category"]
    sales = float(row["Sales"])
    profit = float(row["Profit"])

    if category not in category_sales:
        category_sales[category] = 0
        category_profits[category] = 0

    category_sales[category] += sales
    category_profits[category] += profit


# Calculate profit margin
print("\nCategory Profit Margins:")

for category in category_sales:
    margin = (category_profits[category] / category_sales[category]) * 100

    print(f"{category}: {margin:.2f}%")


print("\nProfit by Category:")
print(category_profits)

# Find category with the lowest profit
lowest_category = min(category_profits, key=category_profits.get)

print("\nLeast Profitable Category:", lowest_category)
print("Profit:", category_profits[lowest_category])


# Test Task 1 and Task 2
sample_sales = [100, 200, 50, 300]

print("\nTest Total Sales:", total_sales(sample_sales))
print("Sales Above 100:", above_threshold(sample_sales, 100))


def total_by(rows, key_column, value_column):

    totals = {}
    bad_rows = 0

    for row in rows:
        try:
            key = row[key_column]
            value = float(row[value_column])

            if key not in totals:
                totals[key] = 0

            totals[key] += value

        except (KeyError, ValueError, TypeError):
            bad_rows += 1
            continue

    return totals, bad_rows


# Calculate sales by region
region_totals, bad_sales_rows = total_by(
    rows, "Region", "Sales"
)

# Calculate profit by category
category_profits, bad_profit_rows = total_by(
    rows, "Category", "Profit"
)

print("Region Sales:", region_totals)
print("Category Profit:", category_profits)

print("Bad sales rows:", bad_sales_rows)
print("Bad profit rows:", bad_profit_rows)


negative_profit_count = 0
bad_profit_count = 0

for row in rows:
    try:
        profit = float(row["Profit"])

        if profit < 0:
            negative_profit_count += 1

    except (KeyError, ValueError, TypeError):
        bad_profit_count += 1
        continue

print("Negative profit rows:", negative_profit_count)
print("Invalid profit rows:", bad_profit_count)
