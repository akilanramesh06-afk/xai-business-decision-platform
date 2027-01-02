import pytest

from src.data import load_data
from src.discount_bands import add_discount_band

pytestmark = pytest.mark.requires_data


def test_no_missing_values():
    df = load_data()
    assert df.isna().sum().sum() == 0


def test_order_dates_are_valid():
    df = load_data()
    assert df["Order Date"].notna().all()
    assert df["Ship Date"].notna().all()


def test_ship_date_not_before_order_date():
    df = load_data()
    assert (df["Ship Date"] >= df["Order Date"]).all()


def test_sales_are_positive():
    df = load_data()
    assert (df["Sales"] > 0).all()


def test_quantity_is_positive():
    df = load_data()
    assert (df["Quantity"] > 0).all()


def test_discount_is_between_zero_and_one():
    df = load_data()
    assert df["Discount"].between(0, 1).all()


def test_profit_does_not_exceed_sales():
    df = load_data()
    assert (df["Profit"] <= df["Sales"]).all()


def test_shipping_days_are_between_zero_and_seven():
    df = load_data()
    shipping_days = (df["Ship Date"] - df["Order Date"]).dt.days
    assert shipping_days.between(0, 7).all()

def test_cleaned_dataset_has_expected_shape():
    df = load_data()
    assert df.shape == (9994, 29)


def test_postal_codes_have_five_characters():
    df = load_data()
    postal_codes = df["Postal Code"].astype("string")

    assert postal_codes.str.len().eq(5).all()


def test_text_columns_have_no_mojibake():
    df = load_data()

    suspicious_patterns = ["�", "Ã", "Â", "â€™", "ðŸ"]

    text_columns = df.select_dtypes(include=["object", "string"])

    for column in text_columns.columns:
        values = text_columns[column].astype("string")

        for pattern in suspicious_patterns:
            assert not values.str.contains(
                pattern,
                regex=False,
                na=False
            ).any(), f"Possible encoding corruption in {column}"


def test_discount_band_counts():
    df = load_data()
    df = add_discount_band(df)

    expected_counts = {
        "None": 4798,
        "Low": 3803,
        "Mid": 460,
        "High": 933,
        "Unknown": 0,
    }

    actual_counts = (
        df["Discount_Band"]
        .value_counts()
        .reindex(list(expected_counts.keys()), fill_value=0)
        .to_dict()
    )

    assert actual_counts == expected_counts