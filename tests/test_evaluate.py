
import numpy as np
import pytest

from src.evaluate import evaluate


def test_perfect_predictions():
    actual = [100, 200, 300]
    predicted = [100, 200, 300]

    result = evaluate(actual, predicted)

    assert result["MAE"] == 0
    assert result["MSE"] == 0
    assert result["RMSE"] == 0
    assert result["R2"] == 1
    assert result["WAPE"] == 0
    assert result["Bias"] == 0


def test_rmse_greater_than_or_equal_to_mae():
    actual = [100, 200, 300, 400]
    predicted = [110, 190, 320, 380]

    result = evaluate(actual, predicted)

    assert result["RMSE"] >= result["MAE"]


def test_underprediction_has_negative_bias():
    actual = [100, 200, 300]
    predicted = [90, 180, 270]

    result = evaluate(actual, predicted)

    assert result["Bias"] < 0


def test_overprediction_has_positive_bias():
    actual = [100, 200, 300]
    predicted = [110, 220, 330]

    result = evaluate(actual, predicted)

    assert result["Bias"] > 0


def test_different_array_lengths_raise_error():
    with pytest.raises(ValueError):
        evaluate([100, 200], [100])


def test_empty_arrays_raise_error():
    with pytest.raises(ValueError):
        evaluate([], [])


def test_nan_values_raise_error():
    with pytest.raises(ValueError):
        evaluate([100, np.nan], [100, 200])

def test_known_evaluation_metrics():
    actual = [100, 200, 300, 400]
    predicted = [110, 190, 320, 380]

    result = evaluate(actual, predicted)

    assert result["MAE"] == pytest.approx(15.00)
    assert result["MSE"] == pytest.approx(250.00)
    assert result["WAPE"] == pytest.approx(6.00)
    assert result["R2"] == pytest.approx(0.98, abs=0.01)
