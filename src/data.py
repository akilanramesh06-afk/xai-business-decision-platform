
from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "clean"
    / "superstore_clean.csv"
)


@st.cache_data
def load_data():
    """Load and validate the cleaned Superstore dataset."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(
        DATA_FILE,
        encoding="utf-8-sig",
        dtype={"Postal Code": str},
        parse_dates=["Order Date", "Ship Date"]
    )

    required_columns = [
        "Order Date",
        "Region",
        "Category",
        "Sales",
        "Profit"
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    return df
