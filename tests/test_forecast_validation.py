
import numpy as np
import pandas as pd
import pytest

from src.forecast import make_feature_rows, forecast_next_month


FEATURES = [
    "t",
    "prev_month_sales",
    "Region_East",
    "Region_South",
    "Region_West",
    "Category_Office Supplies",
    "Category_Technology",
    *[f"Month_{month}" for month in range(2, 13)],
]


class DummyModel:
    def predict(self, X):
        return np.full(len(X), 100.0)


class NonFiniteModel:
    def predict(self, X):
        return np.full(len(X), np.nan)


def make_valid_rows():
    return pd.DataFrame({
        "Region": ["Central"],
        "Category": ["Furniture"],
        "Month": [2],
        "t": [49],
        "prev_month_sales": [1000.0],
    })


def make_valid_panel():
    regions = ["Central", "East", "South", "West"]
    categories = ["Furniture", "Office Supplies", "Technology"]

    return pd.DataFrame([
        {
            "MonthDate": pd.Timestamp("2018-01-01"),
            "Region": region,
            "Category": category,
            "Sales": 1000.0,
        }
        for region in regions
        for category in categories
    ])


# make_feature_rows validation tests

def test_make_feature_rows_rejects_missing_columns():
    rows = pd.DataFrame({"Region": ["West"]})

    with pytest.raises(ValueError, match="Missing forecast columns"):
        make_feature_rows(rows, FEATURES)


def test_make_feature_rows_rejects_empty_rows():
    rows = make_valid_rows().iloc[0:0]

    with pytest.raises(ValueError, match="cannot be empty"):
        make_feature_rows(rows, FEATURES)


@pytest.mark.parametrize("region", ["Unknown", "North"])
def test_make_feature_rows_rejects_unknown_region(region):
    rows = make_valid_rows()
    rows["Region"] = region

    with pytest.raises(ValueError, match="Unknown region"):
        make_feature_rows(rows, FEATURES)


def test_make_feature_rows_rejects_unknown_category():
    rows = make_valid_rows()
    rows["Category"] = "Unknown"

    with pytest.raises(ValueError, match="Unknown category"):
        make_feature_rows(rows, FEATURES)


@pytest.mark.parametrize("month", [0, 13])
def test_make_feature_rows_rejects_invalid_month(month):
    rows = make_valid_rows()
    rows["Month"] = month

    with pytest.raises(ValueError, match="Month must be an integer"):
        make_feature_rows(rows, FEATURES)


def test_make_feature_rows_rejects_fractional_month():
    rows = make_valid_rows()
    rows["Month"] = 2.5

    with pytest.raises(ValueError, match="Month must contain integers"):
        make_feature_rows(rows, FEATURES)


@pytest.mark.parametrize("column", ["t", "prev_month_sales"])
def test_make_feature_rows_rejects_non_finite_values(column):
    rows = make_valid_rows()
    rows[column] = np.nan

    with pytest.raises(ValueError, match="finite values"):
        make_feature_rows(rows, FEATURES)


def test_make_feature_rows_rejects_negative_previous_sales():
    rows = make_valid_rows()
    rows["prev_month_sales"] = -100

    with pytest.raises(ValueError, match="cannot be negative"):
        make_feature_rows(rows, FEATURES)


def test_make_feature_rows_preserves_feature_order():
    result = make_feature_rows(make_valid_rows(), FEATURES)

    assert list(result.columns) == FEATURES
    assert result.shape == (1, len(FEATURES))
def test_make_feature_rows_supports_reordered_features():
    rows = make_valid_rows()

    canonical_result = make_feature_rows(rows, FEATURES)

    reordered_features = [
        "prev_month_sales",
        "Month_2",
        "Region_West",
        "t",
        "Category_Technology",
        "Region_East",
        "Month_3",
        "Category_Office Supplies",
        "Region_South",
        "Month_4",
        "Month_5",
        "Month_6",
        "Month_7",
        "Month_8",
        "Month_9",
        "Month_10",
        "Month_11",
        "Month_12",
    ]

    reordered_result = make_feature_rows(rows, reordered_features)

    assert list(reordered_result.columns) == reordered_features

    pd.testing.assert_frame_equal(
        reordered_result,
        canonical_result[reordered_features],
    )

# forecast_next_month validation tests

def test_forecast_rejects_missing_panel_columns():
    panel = pd.DataFrame({"Region": ["West"]})

    with pytest.raises(ValueError, match="Panel is missing columns"):
        forecast_next_month(panel, DummyModel(), FEATURES)


def test_forecast_rejects_empty_panel():
    panel = make_valid_panel().iloc[0:0]

    with pytest.raises(ValueError, match="cannot be empty"):
        forecast_next_month(panel, DummyModel(), FEATURES)


@pytest.mark.parametrize("sales", [-100.0, np.nan, np.inf])
def test_forecast_rejects_invalid_sales(sales):
    panel = make_valid_panel()
    panel.loc[0, "Sales"] = sales

    with pytest.raises(ValueError, match="finite and non-negative"):
        forecast_next_month(panel, DummyModel(), FEATURES)


def test_forecast_rejects_unknown_region():
    panel = make_valid_panel()
    panel.loc[0, "Region"] = "Unknown"

    with pytest.raises(ValueError, match="unknown region"):
        forecast_next_month(panel, DummyModel(), FEATURES)


def test_forecast_rejects_unknown_category():
    panel = make_valid_panel()
    panel.loc[0, "Category"] = "Unknown"

    with pytest.raises(ValueError, match="unknown category"):
        forecast_next_month(panel, DummyModel(), FEATURES)


def test_forecast_rejects_incomplete_series():
    panel = make_valid_panel().iloc[:-1]

    with pytest.raises(ValueError, match="Expected 12"):
        forecast_next_month(panel, DummyModel(), FEATURES)


def test_forecast_rejects_non_dictionary_override():
    with pytest.raises(TypeError, match="must be a dictionary"):
        forecast_next_month(
            make_valid_panel(),
            DummyModel(),
            FEATURES,
            prev_sales_override=["invalid"],
        )


def test_forecast_rejects_invalid_override_key():
    with pytest.raises(ValueError, match="Override keys"):
        forecast_next_month(
            make_valid_panel(),
            DummyModel(),
            FEATURES,
            prev_sales_override={"West": 1000},
        )


def test_forecast_rejects_unknown_override_series():
    with pytest.raises(ValueError, match="Unknown series"):
        forecast_next_month(
            make_valid_panel(),
            DummyModel(),
            FEATURES,
            prev_sales_override={("North", "Furniture"): 1000},
        )


@pytest.mark.parametrize("value", [-1, np.nan, np.inf])
def test_forecast_rejects_invalid_override_sales(value):
    with pytest.raises(ValueError, match="finite and non-negative"):
        forecast_next_month(
            make_valid_panel(),
            DummyModel(),
            FEATURES,
            prev_sales_override={("West", "Technology"): value},
        )


def test_forecast_rejects_non_finite_model_predictions():
    with pytest.raises(ValueError, match="non-finite predictions"):
        forecast_next_month(
            make_valid_panel(),
            NonFiniteModel(),
            FEATURES,
        )


def test_forecast_accepts_valid_override():
    series, total = forecast_next_month(
        make_valid_panel(),
        DummyModel(),
        FEATURES,
        prev_sales_override={("West", "Technology"): 5000},
    )

    assert len(series) == 12
    assert total["forecast"] == pytest.approx(1200.0)

@pytest.mark.parametrize("month", ["invalid", "February", ""])
def test_make_feature_rows_rejects_non_numeric_month(month):
    rows = make_valid_rows()
    rows["Month"] = month

    with pytest.raises((ValueError, TypeError)):
        make_feature_rows(rows, FEATURES)


@pytest.mark.parametrize("column", ["t", "prev_month_sales"])
def test_make_feature_rows_rejects_non_numeric_values(column):
    rows = make_valid_rows()
    rows[column] = "invalid"

    with pytest.raises((ValueError, TypeError)):
        make_feature_rows(rows, FEATURES)


def test_make_feature_rows_does_not_modify_original_rows():
    rows = make_valid_rows()
    original = rows.copy(deep=True)

    make_feature_rows(rows, FEATURES)

    pd.testing.assert_frame_equal(rows, original)


def test_make_feature_rows_accepts_numeric_string_values():
    rows = make_valid_rows()
    rows["Month"] = "2"
    rows["t"] = "49"
    rows["prev_month_sales"] = "1000"

    result = make_feature_rows(rows, FEATURES)

    assert result.loc[0, "Month_2"] == 1
    assert result.loc[0, "t"] == 49
    assert result.loc[0, "prev_month_sales"] == 1000