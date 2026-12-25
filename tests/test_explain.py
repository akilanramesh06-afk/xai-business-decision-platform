
import pytest

from src.explain import (
    group_shap_contributions,
    explain_prediction
)


def test_group_shap_contributions():
    shap_values = [100, -50, 200, 30, 20]

    feature_names = [
        "Region_West",
        "Category_Technology",
        "Month_11",
        "t",
        "prev_month_sales"
    ]

    grouped = group_shap_contributions(shap_values, feature_names)

    assert grouped["Region"] == 100
    assert grouped["Category"] == -50
    assert grouped["Month"] == 200
    assert grouped["Time Trend"] == 30
    assert grouped["Previous Month Sales"] == 20

    assert sum(grouped.values()) == sum(shap_values)


def test_explain_prediction_exact_text():
    shap_values = [100, -50, 200, 30, 20]

    feature_names = [
        "Region_West",
        "Category_Technology",
        "Month_11",
        "t",
        "prev_month_sales"
    ]

    result = explain_prediction(
        shap_values,
        4000,
        feature_names
    )

    expected = """Model output: $4,300.00.
Displayed forecast: $4,300.00.
SHAP baseline (average training prediction): $4,000.00.
Grouped contributions:
- Region: +$100.00
- Category: -$50.00
- Month: +$200.00
- Time Trend: +$30.00
- Previous Month Sales: +$20.00"""

    assert result == expected


def test_unknown_feature_raises_error():
    with pytest.raises(ValueError, match="Unknown feature"):
        group_shap_contributions(
            [100],
            ["unexpected_feature"]
        )


def test_negative_forecast_message():
    shap_values = [-500]

    result = explain_prediction(
        shap_values,
        200,
        ["Region_West"]
    )

    assert "Model output: -$300.00." in result
    assert "Displayed forecast: $0.00." in result
    assert "raw model output was negative" in result
