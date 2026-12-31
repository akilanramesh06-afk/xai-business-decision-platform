
import sys
from pathlib import Path

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_DIR = PROJECT_ROOT / "app"

sys.path.insert(0, str(APP_DIR))

import views.home as home_view


def test_build_insights_generates_all_insights(monkeypatch):
    monkeypatch.setattr(
        home_view,
        "region_metrics",
        lambda data: pd.DataFrame({
            "Region": ["West", "East"],
            "sales": [1000, 800],
        }),
    )

    monkeypatch.setattr(
        home_view,
        "category_metrics",
        lambda data: pd.DataFrame({
            "Category": ["Technology", "Furniture"],
            "margin_pct": [20.0, 5.0],
        }),
    )

    monkeypatch.setattr(
        home_view,
        "subcategory_metrics",
        lambda data: pd.DataFrame({
            "Sub-Category": ["Phones", "Tables"],
            "margin_pct": [25.0, -5.0],
        }),
    )

    monkeypatch.setattr(
        home_view,
        "discount_band_metrics",
        lambda data: pd.DataFrame({
            "Discount_Band": ["Low", "High"],
            "loss_rate_pct": [10.0, 80.0],
        }),
    )

    result = home_view._build_insights(pd.DataFrame({"Sales": [100]}))

    assert len(result) == 5
    assert any("West leads regional sales" in item[0] for item in result)
    assert any("Technology has the strongest" in item[0] for item in result)
    assert any("Furniture has the weakest" in item[0] for item in result)
    assert any("Tables has the lowest" in item[0] for item in result)
    assert any("High discount band has the highest" in item[0] for item in result)


def test_build_insights_handles_empty_metrics(monkeypatch):
    empty = pd.DataFrame()

    monkeypatch.setattr(
        home_view, "region_metrics", lambda data: empty
    )
    monkeypatch.setattr(
        home_view, "category_metrics", lambda data: empty
    )
    monkeypatch.setattr(
        home_view, "subcategory_metrics", lambda data: empty
    )
    monkeypatch.setattr(
        home_view, "discount_band_metrics",
        lambda data: pd.DataFrame({
            "Discount_Band": ["Unknown"],
            "loss_rate_pct": [0.0],
        }),
    )

    result = home_view._build_insights(pd.DataFrame())

    assert result == []


def test_build_insights_ignores_unknown_discount_band(monkeypatch):
    empty = pd.DataFrame()

    monkeypatch.setattr(
        home_view, "region_metrics", lambda data: empty
    )
    monkeypatch.setattr(
        home_view, "category_metrics", lambda data: empty
    )
    monkeypatch.setattr(
        home_view, "subcategory_metrics", lambda data: empty
    )
    monkeypatch.setattr(
        home_view,
        "discount_band_metrics",
        lambda data: pd.DataFrame({
            "Discount_Band": ["Unknown", "Unknown"],
            "loss_rate_pct": [90.0, 95.0],
        }),
    )

    result = home_view._build_insights(pd.DataFrame())

    assert result == []
