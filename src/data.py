from pathlib import Path

import pandas as pd

from src.errors import DataError


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "clean"
    / "superstore_clean.csv"
)

EXPECTED_SHAPE = (9994, 29)

REQUIRED_COLUMNS = [
    "Order Date",
    "Ship Date",
    "Region",
    "Category",
    "Sales",
    "Profit",
]


def load_data():
    """Load and validate the cleaned Superstore dataset."""

    if not DATA_FILE.is_file():
        raise DataError(
            f"Dataset not found: {DATA_FILE}. "
            "Run `python src/clean.py` first."
        )

    try:
        df = pd.read_csv(
            DATA_FILE,
            encoding="utf-8-sig",
            dtype={"Postal Code": str},
            parse_dates=["Order Date", "Ship Date"],
        )
    except Exception as exc:
        raise DataError(
            f"Could not read cleaned dataset: {exc}"
        ) from exc

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise DataError(
            f"Missing required columns: {missing}. "
            "Regenerate the dataset using `python src/clean.py`."
        )

    if df.shape != EXPECTED_SHAPE:
        raise DataError(
            f"Unexpected dataset shape: {df.shape}. "
            f"Expected {EXPECTED_SHAPE}. "
            "Regenerate the dataset using `python src/clean.py`."
        )

    return df