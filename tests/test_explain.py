
import numpy as np
import pytest

from src.explain import (
    explain_prediction,
    group_shap_contributions
)


def test_grouped_contributions_sum_to_prediction():
    feature_names = [
        "t",
        "prev_month_sales",
        "Region_East",
        "Region_South",
        "Region_West",
        "Category_Office Supplies",
        "Category_Technology",
        "Month_10",
        "Month_11",
        "Month_12",
        "Month_2",
        "Month_3",
        "Month_4",
        "Month_5",
        "Month_6",
        "Month_7",
        "Month_8",
        "Month_9"
    ]

    shap_values = np.array([
        100, 200, 300, -50, 150,
        25, 75, 400, 500, -100,
        -20, 30, 40, 50, 60, 70, 80, 90
    ], dtype=float)

    base_value = 4000

    grouped = group_shap_contributions(
        shap_values,
        feature_names
    )

    prediction = base_value + sum(grouped.values())

    assert np.isclose(
        prediction,
        base_value + shap_values.sum()
    )


def test_explanation_contains_forecast_and_drivers():
    feature_names = [
        "t",
        "prev_month_sales",
        "Region_West",
        "Month_11"
    ]

    shap_values = np.array([
        100,
        200,
        300,
        500
    ])

    explanation = explain_prediction(
        shap_values,
        4000,
        feature_names,
        top_k=2
    )

    assert "Forecast:" in explanation
    assert "Typical month" in explanation
    assert "Month" in explanation
    assert "Region" in explanation


def test_top_k_must_be_positive():
    with pytest.raises(ValueError):
        explain_prediction(
            np.array([100.0]),
            4000,
            ["t"],
            top_k=0
        )
