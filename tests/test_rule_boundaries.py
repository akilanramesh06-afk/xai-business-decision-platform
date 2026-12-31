
import pandas as pd
import pytest

from src.rules import (
    rule_r1_loss_subcategory,
    rule_r2_discount_exposure,
    rule_r3_unprofitable_state,
    rule_r4_high_revenue_low_profit,
    rule_r5_forecast_change,
)

CFG = {
    "r1_min_sales": 40000,
    "r2_loss_rate_pct": 80,
    "r3_min_sales": 50000,
    "r4_low_margin_pct": 5,
    "r5_change_pct": 25,
}


def test_r1_sales_boundary():
    data = pd.DataFrame({
        "Sub-Category": ["Below", "Exact", "Above"],
        "sales": [39999, 40000, 40001],
        "profit": [-1000, -1000, -1000],
        "margin_pct": [-2, -2, -2],
    })

    result = rule_r1_loss_subcategory(data, CFG)

    assert {item["entity"] for item in result} == {"Exact", "Above"}


def test_r2_loss_rate_boundary():
    data = pd.DataFrame({
        "Discount_Band": ["Below", "Exact", "Above"],
        "sales": [10000, 10000, 10000],
        "profit": [-1000, -1000, -1000],
        "loss_rate_pct": [79.99, 80, 80.01],
        "average_discount": [0.2, 0.2, 0.2],
    })

    result = rule_r2_discount_exposure(data, CFG)

    assert {item["entity"] for item in result} == {"Above"}


def test_r3_sales_boundary():
    data = pd.DataFrame({
        "State": ["Below", "Exact", "Above"],
        "sales": [49999, 50000, 50001],
        "profit": [-1000, -1000, -1000],
        "margin_pct": [-2, -2, -2],
    })

    result = rule_r3_unprofitable_state(data, CFG)

    assert {item["entity"] for item in result} == {"Exact", "Above"}


def test_r4_margin_boundary():
    data = pd.DataFrame({
        "Sub-Category": ["Zero", "Below", "Exact", "Above"],
        "sales": [200000, 210000, 220000, 230000],
        "profit": [0, 8000, 11000, 14000],
        "margin_pct": [0, 4.99, 5, 5.01],
    })

    result = rule_r4_high_revenue_low_profit(data, CFG)

    assert {item["entity"] for item in result} == {"Zero", "Below"}



def test_r4_margin_boundary():
    data = pd.DataFrame({
        "Sub-Category": [
            "Control1", "Control2", "Control3", "Control4",
            "Zero", "Below", "Exact", "Above"
        ],
        "sales": [
            10000, 20000, 30000, 40000,
            200000, 210000, 220000, 230000
        ],
        "profit": [
            1000, 2000, 3000, 4000,
            0, 8000, 11000, 14000
        ],
        "margin_pct": [
            10, 10, 10, 10,
            0, 4.99, 5, 5.01
        ],
    })

    result = rule_r4_high_revenue_low_profit(data, CFG)

    assert {item["entity"] for item in result} == {"Zero", "Below"}


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (-25.01, True),
        (-25, False),
        (-24.99, False),
        (24.99, False),
        (25, False),
        (25.01, True),
    ],
)
def test_r5_forecast_change_boundary(change, expected):
    data = pd.DataFrame({
        "forecast_month": [pd.Timestamp("2018-01-01")],
        "forecast_sales": [40000],
        "last_year_sales": [50000],
        "change_vs_last_year_pct": [change],
        "trailing_3m_average": [45000],
        "change_vs_trailing_3m_pct": [0],
    })

    result = rule_r5_forecast_change(data, CFG)

    assert bool(result) is expected

