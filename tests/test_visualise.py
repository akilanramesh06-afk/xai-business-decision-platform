
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from src.visualise import (
    save_fig,
    pd_is_missing,
    plot_discount_loss_rate,
    plot_subcategory_discount_loss,
    plot_sales_seasonality,
    plot_subcategory_profitability,
    plot_central_state_profitability,
    plot_product_pareto,
)


def test_save_fig_without_output_directory():
    fig, ax = plt.subplots()

    result = save_fig(fig)

    assert result is fig
    plt.close(fig)


def test_save_fig_creates_output_file(tmp_path):
    fig, ax = plt.subplots()

    result = save_fig(fig, tmp_path, "test_chart.png")

    assert result is fig
    assert (tmp_path / "test_chart.png").is_file()
    plt.close(fig)


@pytest.mark.parametrize(
    "value, expected",
    [
        (None, True),
        (float("nan"), True),
        (10.0, False),
        ("value", False),
    ],
)
def test_pd_is_missing(value, expected):
    assert pd_is_missing(value) == expected

def test_plot_discount_loss_rate(tmp_path):
    data = pd.DataFrame({
        "Discount_Band": ["None", "Low", "Mid", "High"],
        "Transactions": [100, 200, 150, 80],
        "Loss_Rate": [5, 10, 30, 60],
    })

    result = plot_discount_loss_rate(data, tmp_path)

    assert result is not None
    assert (tmp_path / "chart1_discount_loss_rate.png").is_file()
    plt.close(result)


def test_plot_discount_loss_rate_rejects_missing_columns():
    data = pd.DataFrame({"Discount_Band": ["Low"]})

    with pytest.raises(ValueError, match="missing columns"):
        plot_discount_loss_rate(data)


def test_plot_subcategory_discount_loss(tmp_path):
    data = pd.DataFrame({
        "Sub-Category": ["Binders", "Phones", "Tables"],
        "Discount_Band": ["Low", "Mid", "High"],
        "Transactions": [100, 0, 50],
        "Loss_Rate": [10, 0, 30],
    })

    result = plot_subcategory_discount_loss(data, data, tmp_path)

    assert result is not None
    assert (
        tmp_path / "chart1b_subcategory_discount_loss.png"
    ).is_file()
    plt.close(result)


def test_plot_subcategory_discount_loss_rejects_missing_columns():
    data = pd.DataFrame({"Sub-Category": ["Tables"]})

    with pytest.raises(ValueError, match="missing columns"):
        plot_subcategory_discount_loss(data, data)


def test_plot_sales_seasonality(tmp_path):
    data = pd.DataFrame({
        "Year": [2014, 2014, 2015, 2015],
        "Month": [1, 2, 1, 2],
        "Sales": [1000, 1500, 1200, 1700],
    })

    result = plot_sales_seasonality(data, tmp_path)

    assert result is not None
    assert (tmp_path / "chart2_sales_seasonality.png").is_file()
    plt.close(result)


def test_plot_sales_seasonality_rejects_missing_columns():
    data = pd.DataFrame({"Year": [2014]})

    with pytest.raises(ValueError, match="missing columns"):
        plot_sales_seasonality(data)


def test_plot_subcategory_profitability(tmp_path):
    data = pd.DataFrame(
        {"Profit_Margin": [-5.0, 1.0, 8.0]},
        index=pd.Index(
            ["Tables", "Machines", "Phones"],
            name="Sub-Category",
        ),
    )

    result = plot_subcategory_profitability(data, tmp_path)

    assert result is not None
    assert (
        tmp_path / "chart3_subcategory_profitability.png"
    ).is_file()
    plt.close(result)


def test_plot_subcategory_profitability_rejects_missing_column():
    data = pd.DataFrame({"Profit": [100]})

    with pytest.raises(ValueError, match="Profit_Margin"):
        plot_subcategory_profitability(data)


def test_plot_central_state_profitability(tmp_path):
    data = pd.DataFrame(
        {
            "Profit_Margin": [-10, -5, 8],
            "Average_Discount": [0.25, 0.20, 0.10],
            "Transactions": [100, 200, 300],
        },
        index=["Illinois", "Texas", "Indiana"],
    )

    result = plot_central_state_profitability(data, tmp_path)

    assert result is not None
    assert (
        tmp_path / "chart4_central_state_profitability.png"
    ).is_file()
    plt.close(result)


def test_plot_central_state_profitability_rejects_missing_columns():
    data = pd.DataFrame({"Profit_Margin": [-5]})

    with pytest.raises(ValueError, match="missing columns"):
        plot_central_state_profitability(data)


def test_plot_product_pareto(tmp_path):
    data = pd.DataFrame({
        "Product ID": ["P1", "P2", "P3", "P4"],
        "Product Name": ["A", "B", "C", "D"],
        "Sales": [500, 300, 150, 50],
    })

    result = plot_product_pareto(data, tmp_path)

    assert result is not None
    assert (tmp_path / "chart5_product_pareto.png").is_file()
    plt.close(result)


@pytest.mark.parametrize(
    "data",
    [
        pd.DataFrame(columns=["Product ID", "Product Name", "Sales"]),
        pd.DataFrame({
            "Product ID": ["P1"],
            "Product Name": ["A"],
            "Sales": [0],
        }),
        pd.DataFrame({
            "Product ID": ["P1"],
            "Product Name": ["A"],
            "Sales": [-100],
        }),
    ],
)
def test_plot_product_pareto_rejects_invalid_sales(data):
    with pytest.raises(ValueError, match="positive total sales"):
        plot_product_pareto(data)


def test_plot_product_pareto_rejects_missing_columns():
    data = pd.DataFrame({"Product ID": ["P1"]})

    with pytest.raises(ValueError, match="missing columns"):
        plot_product_pareto(data)
