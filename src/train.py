
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import json
import joblib
from pathlib import Path
from sklearn.linear_model import LinearRegression


def train_linear_regression_v2(panel, train, test):
    """
    Train Version 2 Linear Regression.

    Uses one-hot encoding for Region, Category and Month.
    Evaluates training and testing MAE.

    Returns:
        model, train_predictions, test_predictions, metrics
    """

    feature_columns = [
        "Month",
        "t",
        "prev_month_sales",
        "Region",
        "Category"
    ]

    features = panel[feature_columns].copy()

    features = pd.get_dummies(
        features,
        columns=["Region", "Category", "Month"],
        drop_first=True,
        dtype=int
    )

    X_train = features.loc[train.index]
    X_test = features.loc[test.index]

    y_train = train["Sales"]
    y_test = test["Sales"]

    model = LinearRegression()
    model.fit(X_train, y_train)

    train_predictions = model.predict(X_train)
    test_predictions = model.predict(X_test)

    metrics = {
        "train_mae": mean_absolute_error(
            y_train, train_predictions
        ),
        "test_mae": mean_absolute_error(
            y_test, test_predictions
        )
    }

    return model, train_predictions, test_predictions, metrics
def train_final_model(X, y, feature_names, model_dir):
    """
    Train and save the final Version 2 OLS model.

    Parameters
    ----------
    X : pandas DataFrame
        Complete historical feature matrix.
    y : pandas Series
        Corresponding sales target.
    feature_names : list
        Ordered feature names.
    model_dir : Path
        Destination directory for model artifacts.
    """

    model_dir = Path(model_dir)
    model_dir.mkdir(parents=True, exist_ok=True)

    if X.columns.duplicated().any():
        raise ValueError("Duplicate feature columns detected.")

    if len(feature_names) != len(set(feature_names)):
        raise ValueError("Duplicate feature names detected.")

    if list(X.columns) != list(feature_names):
        raise ValueError("Feature names do not match X column order.")

    if X.isna().any().any() or y.isna().any():
        raise ValueError("Missing values found in training data.")

    if len(X) != len(y):
        raise ValueError("X and y have different row counts.")

    model = LinearRegression()
    model.fit(X, y)

    model_path = model_dir / "sales_model.joblib"
    features_path = model_dir / "features.json"

    joblib.dump(model, model_path)

    with open(features_path, "w", encoding="utf-8") as file:
        json.dump(feature_names, file, indent=4)

    print(f"Model saved: {model_path}")
    print(f"Features saved: {features_path}")
    print(f"Training observations: {len(X)}")
    print(f"Feature count: {len(feature_names)}")

    return model

import numpy as np


def predict_sales(model, X):
    """
    Generate non-negative sales predictions.
    """

    predictions = model.predict(X)

    return np.clip(
        predictions,
        a_min=0,
        a_max=None
    )