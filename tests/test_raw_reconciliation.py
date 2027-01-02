
import csv
from collections import defaultdict
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "Sample - Superstore.csv"


@pytest.mark.requires_raw
def test_raw_csv_independent_reconciliation():
    total_rows = 0
    total_sales = 0.0
    total_profit = 0.0
    total_quantity = 0
    loss_rows = 0
    order_ids = set()
    regional_sales = defaultdict(float)

    with RAW_FILE.open(
        "r",
        encoding="cp1252",
        newline=""
    ) as file:
        reader = csv.DictReader(file)

        for row in reader:
            sales = float(row["Sales"])
            profit = float(row["Profit"])

            total_rows += 1
            total_sales += sales
            total_profit += profit
            total_quantity += int(row["Quantity"])
            order_ids.add(row["Order ID"])

            if profit < 0:
                loss_rows += 1

            regional_sales[row["Region"]] += sales

    assert total_rows == 9994
    assert round(total_sales, 2) == 2297200.86
    assert round(total_profit, 2) == 286397.02
    assert total_quantity == 37873
    assert loss_rows == 1871
    assert len(order_ids) == 5009

    expected_regional_sales = {
        "South": 391721.91,
        "West": 725457.82,
        "Central": 501239.89,
        "East": 678781.24,
    }

    assert set(regional_sales) == set(expected_regional_sales)

    for region, expected_sales in expected_regional_sales.items():
        assert round(regional_sales[region], 2) == expected_sales
