
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest
pytestmark = pytest.mark.requires_data

PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP = str(PROJECT_ROOT / "app" / "app.py")


@pytest.mark.parametrize(
    ("region", "category", "expected_heading"),
    [
        ("All", "All", "Overall Business Forecast"),
        ("West", "All", "West Forecast"),
        ("All", "Technology", "Technology Forecast"),
        ("West", "Technology", "West · Technology Forecast"),
    ],
)
def test_prediction_filter_paths(region, category, expected_heading):
    app = AppTest.from_file(
        APP,
        default_timeout=120
    ).run()

    app.radio[0].set_value("Prediction").run()

    app.selectbox(key="forecast_region").set_value(region)
    app.selectbox(key="forecast_category").set_value(category)
    app.run()

    assert not app.exception

    headings = [
        element.value for element in app.subheader
    ]

    assert expected_heading in headings
    assert len(app.metric) >= 1


def test_prediction_what_if_input():
    app = AppTest.from_file(
        APP,
        default_timeout=120
    ).run()

    app.radio[0].set_value("Prediction").run()

    app.selectbox(key="forecast_region").set_value("West")
    app.selectbox(key="forecast_category").set_value("Technology")
    app.run()

    assert not app.exception
    assert len(app.number_input) == 1

    app.number_input[0].set_value(10000.0).run()

    assert not app.exception
    assert len(app.metric) >= 1
