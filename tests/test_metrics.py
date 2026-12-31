
import pytest
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "clean"
    / "superstore_clean.csv"
)

pytestmark = pytest.mark.skipif(
    not DATA_FILE.is_file(),
    reason="Required Superstore dataset is not available"
)

from src.data import load_data
from src.metrics import (
    summary_kpis,
    region_metrics,
    region_category_metrics,
    state_metrics,
    subcategory_metrics,
    discount_band_metrics,
)


@pytest.fixture(scope="module")
def df():
    return load_data()


def test_summary_kpis_match_golden_values(df):
    kpis = summary_kpis(df)

    assert kpis["sales"] == pytest.approx(2297200.86, abs=0.01)
    assert kpis["profit"] == pytest.approx(286397.02, abs=0.01)
    assert kpis["margin_pct"] == pytest.approx(12.47, abs=0.01)
    assert kpis["loss_rate_pct"] == pytest.approx(18.72, abs=0.01)


def test_distinct_orders(df):
    assert df["Order ID"].nunique() == 5009


def test_2017_sales(df):
    sales = df.loc[df["Year"] == 2017, "Sales"].sum()

    assert sales == pytest.approx(733215.26, abs=0.01)


def test_central_category_margins(df):
    result = region_category_metrics(df)
    central = result[result["Region"] == "Central"]

    margins = central.set_index("Category")["margin_pct"]

    assert margins["Furniture"] == pytest.approx(-1.75, abs=0.01)
    assert margins["Office Supplies"] == pytest.approx(5.32, abs=0.01)
    assert margins["Technology"] == pytest.approx(19.77, abs=0.01)


def test_lowest_subcategory_margins(df):
    result = subcategory_metrics(df).set_index("Sub-Category")

    assert result.loc["Tables", "margin_pct"] == pytest.approx(-8.56, abs=0.01)
    assert result.loc["Bookcases", "margin_pct"] == pytest.approx(-3.02, abs=0.01)
    assert result.loc["Supplies", "margin_pct"] == pytest.approx(-2.55, abs=0.01)
    assert result.loc["Machines", "margin_pct"] == pytest.approx(1.79, abs=0.01)


def test_lowest_state_margins(df):
    result = state_metrics(df).set_index("State")

    assert result.loc["Illinois", "margin_pct"] == pytest.approx(-15.73, abs=0.01)
    assert result.loc["Texas", "margin_pct"] == pytest.approx(-15.12, abs=0.01)


def test_discount_band_loss_rates(df):
    result = discount_band_metrics(df).set_index("Discount_Band")

    assert result.loc["None", "loss_rate_pct"] == pytest.approx(0.00, abs=0.01)
    assert result.loc["Low", "loss_rate_pct"] == pytest.approx(13.75, abs=0.01)
    assert result.loc["Mid", "loss_rate_pct"] == pytest.approx(90.22, abs=0.01)
    assert result.loc["High", "loss_rate_pct"] == pytest.approx(100.00, abs=0.01)


def test_region_sales_sum_to_total_sales(df):
    regions = region_metrics(df)

    assert regions["sales"].sum() == pytest.approx(
        df["Sales"].sum(),
        abs=0.01,
    )
