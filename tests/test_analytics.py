import sys
from pathlib import Path
import pytest
APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))


from src.data import load_data
from src.discount_bands import add_discount_band
from services import apply_filters
from views.product_analysis import  (
    product_metrics,
    discount_subcategory_heatmap,
)
from views.regional_analysis import (
    state_discount_comparison,
    regional_finding,
)
from views.sales_analytics import (
    monthly_metrics,
    yearly_metrics,
)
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



@pytest.fixture(scope="module")
def df():
    return load_data()


def test_product_metrics_count_unique_ids(df):
    products = product_metrics(df)

    assert len(products) == 1862
    assert products["Product ID"].nunique() == 1862


def test_top_product_matches_baseline(df):
    products = product_metrics(df)

    top = products.iloc[0]

    assert top["Product_Name"] == "Canon imageCLASS 2200 Advanced Copier"
    assert top["Sales"] == pytest.approx(61599.824, abs=0.001)
    assert top["Profit"] == pytest.approx(25199.928, abs=0.001)


def test_bottom_product_matches_baseline(df):
    products = product_metrics(df)

    bottom = products.sort_values("Profit").iloc[0]

    assert bottom["Product_Name"] == "Cubify CubeX 3D Printer Double Head Print"
    assert bottom["Profit"] == pytest.approx(-8879.9704, abs=0.001)


def test_discount_heatmap_contains_all_subcategories(df):
    heatmap = discount_subcategory_heatmap(df)

    assert heatmap["Sub-Category"].nunique() == 17
    assert heatmap["Discount_Band"].nunique() == 4


def test_discount_heatmap_sample_sizes(df):
    banded = add_discount_band(df)

    expected = banded.groupby("Discount_Band", observed=True).size()

    actual = (
        discount_subcategory_heatmap(df)
        .groupby("Discount_Band")["Order_Lines"]
        .sum()
    )

    for band, count in expected.items():
        assert actual[band] == count


def test_regional_finding_matches_baseline(df):
    finding = regional_finding(df)

    assert "Furniture" in finding
    assert "-1.75%" in finding
    assert "Technology" in finding
    assert "19.77%" in finding


def test_state_discount_comparison(df):
    result = state_discount_comparison(df).set_index("Profitability")

    assert result.loc["Negative-profit state", "Average_Discount"] == pytest.approx(
        0.335686, abs=0.000001
    )

    assert result.loc["Positive-profit state", "Average_Discount"] == pytest.approx(
        0.042397, abs=0.000001
    )


def test_monthly_metrics_cover_48_months(df):
    monthly = monthly_metrics(df)

    assert len(monthly) == 48
    assert monthly["Sales"].sum() == pytest.approx(
        2297200.86, abs=0.01
    )


def test_yearly_metrics_match_2017_baseline(df):
    yearly = yearly_metrics(df).set_index("Year")

    assert yearly.loc[2017, "Sales"] == pytest.approx(
        733215.26, abs=0.01
    )

    assert yearly.loc[2017, "YoY Growth (%)"] == pytest.approx(
        20.36, abs=0.01
    )


def test_global_filters_apply_correctly(df):
    filtered = apply_filters(
        df,
        years=[2017],
        regions=["Central"],
        categories=["Technology"],
    )

    assert filtered["Year"].unique().tolist() == [2017]
    assert filtered["Region"].unique().tolist() == ["Central"]
    assert filtered["Category"].unique().tolist() == ["Technology"]
