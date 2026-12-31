import csv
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

    with RAW_FILE.open(
        "r",
        encoding="cp1252",
        newline=""
    ) as file:
        reader = csv.DictReader(file)

        for row in reader:
            total_rows += 1
            total_sales += float(row["Sales"])
            total_profit += float(row["Profit"])
            total_quantity += int(row["Quantity"])

    assert total_rows == 9994
    assert round(total_sales, 2) == 2297200.86
    assert round(total_profit, 2) == 286397.02
    assert total_quantity == 37873