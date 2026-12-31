import pytest

from src.data import load_data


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