
import pytest
import os
os.environ["MPLBACKEND"] = "Agg"
from streamlit.testing.v1 import AppTest
from pathlib import Path
from src.data import load_data
from src.metrics import region_metrics, summary_kpis
from src.recommendations import generate_recommendations

APP = str(Path(__file__).resolve().parent.parent / "app" / "app.py")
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


def test_kpis_match_baseline():
    k = summary_kpis(load_data())
    assert k["sales"] == pytest.approx(2297200.86, abs=0.01)
    assert k["profit"] == pytest.approx(286397.02, abs=0.01)
    assert k["margin_pct"] == pytest.approx(12.47, abs=0.01)
    assert k["loss_rate_pct"] == pytest.approx(18.72, abs=0.01)
    assert region_metrics(load_data())["sales"].sum() == pytest.approx(k["sales"])


def test_rules_match_day16_notebook():
    records, forecast = generate_recommendations(load_data())
    assert records["rule_id"].value_counts().to_dict() == {
        "R1": 3, "R2": 2, "R3": 6, "R4": 1}
    assert forecast.iloc[0]["forecast_sales"] == pytest.approx(40455.46, abs=0.01)


def test_every_page_renders_and_filters_work():
    app = AppTest.from_file(APP, default_timeout=60).run()
    assert not app.exception
    for page in ["Recommendations", "Prediction", "Explainable AI", "Business Overview"]:
        app.radio[0].set_value(page).run()
        assert not app.exception
    app.multiselect(key="Year").set_value([2017]).run()
    assert not app.exception
    assert app.metric[0].value == f"{(load_data()['Year'] == 2017).sum():,}"
    app.multiselect(key="Region").set_value([]).run()

    assert not app.exception
    assert any(
        "No data matches the selected filters" in message.value
        for message in app.info
    )


def test_prediction_page_renders_forecast():
    app = AppTest.from_file(APP, default_timeout=120).run()

    app.radio[0].set_value("Prediction").run()

    assert not app.exception

    # Confirm January 2018 forecast appears
    metric_values = [metric.value for metric in app.metric]

    assert any(
        "$40,455.46" in str(value)
        for value in metric_values
    )

    # Confirm the main forecast section appears
    headings = [
        element.value for element in app.subheader
    ]

    assert "Overall Business Forecast" in headings


def test_explainable_ai_page_renders():
    app = AppTest.from_file(APP, default_timeout=120).run()

    app.radio[0].set_value("Explainable AI").run()

    assert not app.exception

    # Confirm forecast metric is present
    assert len(app.metric) >= 1

    # Confirm the explanation sections appear
    headings = [
        element.value for element in app.subheader
    ]

    assert "Explainable AI" in headings
    assert "What influenced this forecast?" in headings
    assert "Global Feature Importance" in headings
    assert "Detailed feature contributions" in headings





def test_prediction_page_matches_recommendation_forecast():
    from src.recommendations import build_forecast_metrics

    # Get the forecast used by Recommendations
    recommendation = build_forecast_metrics(load_data())
    expected_forecast = recommendation.iloc[0]["forecast_sales"]

    # Open the Prediction page
    app = AppTest.from_file(APP, default_timeout=120).run()
    app.radio[0].set_value("Prediction").run()

    assert not app.exception

    # Compare the displayed forecast with the recommendation forecast
    expected_display = f"${expected_forecast:,.2f}"

    metric_values = [
        str(metric.value) for metric in app.metric
    ]

    assert expected_display in metric_values

def test_home_page_renders():
    app = AppTest.from_file(APP, default_timeout=60).run()

    assert not app.exception

    page_text = "\n".join(
    element.value
    for element in app.get("header")
    if hasattr(element, "value")
)

    assert len(app.metric) >= 4

def test_new_dashboard_pages_render():
    app = AppTest.from_file(APP, default_timeout=60).run()

    pages = [
        "Sales Analytics",
        "Product Analysis",
        "Regional Analysis",
    ]

    for page in pages:
        navigation = next(
            radio for radio in app.radio
            if radio.label == "Navigation"
        )

        matching_option = next(
            option for option in navigation.options
            if page in option
        )

        navigation.set_value(matching_option).run()

        assert not app.exception, f"{page} failed to render"

def test_empty_filter_shows_info_without_exception():
    app = AppTest.from_file(
        APP,
        default_timeout=60
    ).run()

    app.multiselect(key="Region").set_value([]).run()

    assert not app.exception
    assert any(
        "No data matches the selected filters" in message.value
        for message in app.info
    )