
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

def evaluate(y_true, y_pred):
    """
    Evaluate regression predictions using six metrics.

    Returns:
        Dictionary containing MAE, MSE, RMSE, R2, WAPE and Bias.

    WAPE is expressed as a percentage.
    Bias is expressed as a percentage of total actual sales.
    Positive bias means overprediction.
    Negative bias means underprediction.
    """

    y_true = np.asarray(y_true, dtype=float).ravel()
    y_pred = np.asarray(y_pred, dtype=float).ravel()

    if len(y_true) != len(y_pred):
        raise ValueError("Actual and predicted values must have equal length.")

    if len(y_true) == 0:
        raise ValueError("Evaluation data cannot be empty.")

    if not np.isfinite(y_true).all() or not np.isfinite(y_pred).all():
        raise ValueError("Actual and predicted values must be finite.")

    errors = y_pred - y_true

    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)

    actual_total = np.abs(y_true).sum()

    if actual_total == 0:
        wape = np.nan
        bias = np.nan
    else:
        wape = np.abs(errors).sum() / actual_total * 100
        bias = errors.sum() / actual_total * 100

    r2 = r2_score(y_true, y_pred) if len(y_true) >= 2 else np.nan

    return {
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2": r2,
        "WAPE": wape,
        "Bias": bias
    }