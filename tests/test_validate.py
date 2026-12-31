
import pandas as pd
import pytest

from sklearn.linear_model import LinearRegression

from src.validate import rolling_origin_validate


def make_panel():
    """Create 24 months of training data and one validation month."""
    dates = pd.date_range("2020-01-01", periods=25, freq="MS")

    return pd.DataFrame({
        "MonthDate": dates,
        "Region": ["West"] * 25,
        "Category": ["Technology"] * 25,
        "Sales": [100 + i * 10 for i in range(25)],
        "feature": list(range(25)),
    })


def make_model():
    return LinearRegression()


def test_rejects_missing_validation_month():
    panel = make_panel()

    with pytest.raises(ValueError, match="No validation observations"):
        rolling_origin_validate(
            panel,
            ["feature"],
            make_model,
            ["2022-02-01"],
        )


def test_rejects_insufficient_training_history():
    panel = make_panel()

    with pytest.raises(ValueError, match="Insufficient training history"):
        rolling_origin_validate(
            panel,
            ["feature"],
            make_model,
            ["2020-12-01"],
        )


def test_rejects_missing_features():
    panel = make_panel()

    with pytest.raises(ValueError, match="Missing features"):
        rolling_origin_validate(
            panel,
            ["missing_feature"],
            make_model,
            ["2022-01-01"],
        )


def test_rejects_empty_validation_months():
    panel = make_panel()

    with pytest.raises(ValueError, match="No validation results"):
        rolling_origin_validate(
            panel,
            ["feature"],
            make_model,
            [],
        )


def test_successful_rolling_origin_validation():
    panel = make_panel()

    result = rolling_origin_validate(
        panel,
        ["feature"],
        make_model,
        ["2022-01-01"],
    )

    assert len(result) == 1
    assert "Predicted_Sales" in result.columns
    assert "Validation_Month" in result.columns
    assert result.iloc[0]["Predicted_Sales"] >= 0
