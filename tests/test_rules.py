import pandas as pd
import pytest

from src.rules import (
    rule_r1_loss_subcategory,
    rule_r2_discount_exposure,
    rule_r3_unprofitable_state,
    rule_r4_high_revenue_low_profit,
    rule_r5_forecast_change,
    run_all_rules
)


CFG = {
    "r1_min_sales": 40000,
    "r2_loss_rate_pct": 80,
    "r3_min_sales": 50000,
    "r4_low_margin_pct": 5,
    "r5_change_pct": 25
}

def test_r1_flags_loss_making_subcategory():
    data = pd.DataFrame({
        "Sub-Category": ["Tables", "Chairs"],
        "sales": [50000, 60000],
        "profit": [-5000, 6000],
        "margin_pct": [-10, 10]
    })

    result = rule_r1_loss_subcategory(data, CFG)

    assert len(result) == 1
    assert result[0]["entity"] == "Tables"


def test_r1_ignores_low_sales_and_profitable_items():
    data = pd.DataFrame({
        "Sub-Category": ["Supplies", "Chairs"],
        "sales": [30000, 60000],
        "profit": [-3000, 6000],
        "margin_pct": [-10, 10]
    })

    result = rule_r1_loss_subcategory(data, CFG)

    assert result == []


def test_r1_empty_input():
    data = pd.DataFrame(columns=[
        "Sub-Category", "sales", "profit", "margin_pct"
    ])

    assert rule_r1_loss_subcategory(data, CFG) == []

def test_r2_flags_high_loss_rate_discount_band():
    data = pd.DataFrame({
        "Discount_Band": ["Mid", "Low"],
        "sales": [50000, 40000],
        "profit": [-5000, 5000],
        "loss_rate_pct": [90, 20],
        "average_discount": [0.35, 0.10]
    })

    result = rule_r2_discount_exposure(data, CFG)

    assert len(result) == 1
    assert result[0]["entity"] == "Mid"


def test_r2_ignores_below_threshold():
    data = pd.DataFrame({
        "Discount_Band": ["Low"],
        "sales": [40000],
        "profit": [-1000],
        "loss_rate_pct": [75],
        "average_discount": [0.15]
    })

    assert rule_r2_discount_exposure(data, CFG) == []


def test_r2_empty_input():
    data = pd.DataFrame(columns=[
        "Discount_Band", "sales", "profit",
        "loss_rate_pct", "average_discount"
    ])

    assert rule_r2_discount_exposure(data, CFG) == []

def test_r3_flags_unprofitable_state():
    data = pd.DataFrame({
        "State": ["Texas", "California"],
        "sales": [100000, 120000],
        "profit": [-15000, 20000],
        "margin_pct": [-15, 16]
    })

    result = rule_r3_unprofitable_state(data, CFG)

    assert len(result) == 1
    assert result[0]["entity"] == "Texas"


def test_r3_ignores_low_sales_and_profitable_states():
    data = pd.DataFrame({
        "State": ["Small State", "California"],
        "sales": [30000, 120000],
        "profit": [-5000, 20000],
        "margin_pct": [-16, 16]
    })

    assert rule_r3_unprofitable_state(data, CFG) == []


def test_r3_empty_input():
    data = pd.DataFrame(columns=[
        "State", "sales", "profit", "margin_pct"
    ])

    assert rule_r3_unprofitable_state(data, CFG) == []

def test_r4_flags_high_revenue_low_margin():
    data = pd.DataFrame({
        "Sub-Category": ["Machines", "Chairs", "Tables", "Phones"],
        "sales": [220000, 100000, 250000, 150000],
        "profit": [4400, 12000, -20000, 18000],
        "margin_pct": [2, 12, -8, 12]
    })

    result = rule_r4_high_revenue_low_profit(data, CFG)

    assert len(result) == 1
    assert result[0]["entity"] == "Machines"


def test_r4_ignores_profitable_high_margin_and_loss_items():
    data = pd.DataFrame({
        "Sub-Category": ["Chairs", "Tables"],
        "sales": [200000, 250000],
        "profit": [20000, -20000],
        "margin_pct": [10, -8]
    })

    assert rule_r4_high_revenue_low_profit(data, CFG) == []


def test_r4_empty_input():
    data = pd.DataFrame(columns=[
        "Sub-Category", "sales", "profit", "margin_pct"
    ])

    assert rule_r4_high_revenue_low_profit(data, CFG) == []
    
def test_r5_flags_significant_forecast_decline():
    data = pd.DataFrame({
        "forecast_month": [pd.Timestamp("2018-01-01")],
        "forecast_sales": [30000],
        "last_year_sales": [50000],
        "change_vs_last_year_pct": [-40],
        "trailing_3m_average": [60000],
        "change_vs_trailing_3m_pct": [-50]
    })

    result = rule_r5_forecast_change(data, CFG)

    assert len(result) == 1
    assert result[0]["rule_id"] == "R5"
    assert result[0]["entity"] == "January 2018"


def test_r5_ignores_small_forecast_change():
    data = pd.DataFrame({
        "forecast_sales": [40000],
        "forecast_month": [pd.Timestamp("2018-01-01")],
        "last_year_sales": [44000],
        "change_vs_last_year_pct": [-9.09],
        "trailing_3m_average": [90000],
        "change_vs_trailing_3m_pct": [-55.56]
    })

    assert rule_r5_forecast_change(data, CFG) == []


def test_r5_empty_input():
    data = pd.DataFrame(columns=[
        "forecast_sales",
        "last_year_sales",
        "change_vs_last_year_pct",
        "trailing_3m_average",
        "change_vs_trailing_3m_pct"
    ])

    assert rule_r5_forecast_change(data, CFG) == []


def test_run_all_rules_returns_expected_rule_counts():

    subcategory = pd.DataFrame({
        "Sub-Category": ["Tables", "Bookcases", "Supplies", "Machines"],
        "sales": [206965, 114880, 46673, 189238],
        "profit": [-17725, -3472, -1189, 3384],
        "margin_pct": [-8.56, -3.02, -2.55, 1.79]
    })

    state = pd.DataFrame({
        "State": ["Texas", "Florida"],
        "sales": [170188, 89473],
        "profit": [-25730, -3400],
        "margin_pct": [-15.12, -3.80]
    })

    discount = pd.DataFrame({
        "Discount_Band": ["Mid", "High", "Low"],
        "sales": [100000, 50000, 40000],
        "profit": [-10000, -5000, 5000],
        "loss_rate_pct": [90.45, 100, 20],
        "average_discount": [0.35, 0.70, 0.10]
    })

    forecast = pd.DataFrame({
        "forecast_sales": [40455.46],
        "last_year_sales": [43971.37],
        "change_vs_last_year_pct": [-8.00],
        "trailing_3m_average": [93351.36],
        "change_vs_trailing_3m_pct": [-56.66]
    })

    metrics = {
        "subcategory": subcategory,
        "state": state,
        "discount": discount,
        "forecast": forecast
    }

    result = run_all_rules(metrics, CFG)

    # Verify the number of recommendations per rule.
    counts = (
        result["rule_id"]
        .value_counts()
        .reindex(["R1", "R2", "R3", "R4", "R5"], fill_value=0)
        .to_dict()
    )

    assert counts == {
        "R1": 3,
        "R2": 2,
        "R3": 2,
        "R4": 1,
        "R5": 0
    }

    # Verify the exact entities flagged by each rule.
    expected_entities = {
        "R1": {"Tables", "Bookcases", "Supplies"},
        "R2": {"Mid", "High"},
        "R3": {"Texas", "Florida"},
        "R4": {"Machines"},
        "R5": set()
    }

    for rule_id, expected in expected_entities.items():
        actual = set(
            result.loc[
                result["rule_id"] == rule_id,
                "entity"
            ]
        )

        assert actual == expected, (
            f"{rule_id} entity mismatch: "
            f"expected {expected}, got {actual}"
        )


def test_r5_uses_dynamic_forecast_month():
    data = pd.DataFrame({
        "forecast_month": [pd.Timestamp("2019-02-01")],
        "forecast_sales": [30000],
        "last_year_sales": [50000],
        "change_vs_last_year_pct": [-40],
        "trailing_3m_average": [60000],
        "change_vs_trailing_3m_pct": [-50]
    })

    result = rule_r5_forecast_change(data, CFG)

    assert result[0]["entity"] == "February 2019"

