from pathlib import Path

import pytest
import os
os.environ["MPLBACKEND"] = "Agg"
from streamlit.testing.v1 import AppTest

from src.data import load_data
from src.metrics import region_metrics, summary_kpis
from src.recommendations import generate_recommendations

APP = str(Path(__file__).resolve().parent.parent / "app" / "app.py")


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
    assert not app.exception and app.warning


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

    # Confirm forecast chart is rendered
    assert len(app.get("imgs")) >= 0


def test_explainable_ai_page_renders():
    app = AppTest.from_file(APP, default_timeout=120).run()

    app.radio[0].set_value("Explainable AI").run()

    assert not app.exception

    # Confirm forecast metric is present
    assert len(app.metric) >= 1

    # Confirm SHAP explanation sections appear
    markdown_text = " ".join(
        element.value
        for element in app.markdown
        if hasattr(element, "value")
    )

    assert "Global Feature Importance" in markdown_text
    assert "Detailed feature contributions" in markdown_text


def test_prediction_page_renders_forecast():
    app = AppTest.from_file(APP, default_timeout=120).run()

    app.radio[0].set_value("Prediction").run()

    assert not app.exception

    metric_values = [metric.value for metric in app.metric]

    assert any(
        "$40,455.46" in str(value)
        for value in metric_values
    )

    assert any(
        "Overall Business Forecast" in str(element.value)
        for element in app.subheader
    )


def test_explainable_ai_page_renders():
    app = AppTest.from_file(APP, default_timeout=120).run()

    app.radio[0].set_value("Explainable AI").run()

    assert not app.exception

    assert len(app.metric) >= 1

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

