
import json
import joblib
import numpy as np
import pandas as pd
import pytest

from src.train import (
    train_linear_regression_v2,
    train_final_model,
    predict_sales,
)


def test_train_linear_regression_v2():
    panel = pd.DataFrame({
        "Month": [1, 2, 3, 4, 5, 6],
        "t": [0, 1, 2, 3, 4, 5],
        "prev_month_sales": [100, 110, 120, 130, 140, 150],
        "Region": ["East", "West", "East", "West", "East", "West"],
        "Category": [
            "Furniture", "Technology", "Furniture",
            "Technology", "Furniture", "Technology"
        ],
        "Sales": [110, 120, 130, 140, 150, 160],
    })

    train = panel.iloc[:4]
    test = panel.iloc[4:]

    model, train_predictions, test_predictions, metrics = (
        train_linear_regression_v2(panel, train, test)
    )

    assert len(train_predictions) == len(train)
    assert len(test_predictions) == len(test)
    assert metrics["train_mae"] >= 0
    assert metrics["test_mae"] >= 0
    assert model is not None


def test_train_final_model_saves_artifacts(tmp_path):
    X = pd.DataFrame({
        "feature_a": [1, 2, 3, 4],
        "feature_b": [10, 20, 30, 40],
    })

    y = pd.Series([100, 200, 300, 400])
    feature_names = ["feature_a", "feature_b"]

    model = train_final_model(
        X, y, feature_names, tmp_path
    )

    model_path = tmp_path / "sales_model.joblib"
    features_path = tmp_path / "features.json"

    assert model_path.is_file()
    assert features_path.is_file()

    loaded_model = joblib.load(model_path)

    with open(features_path, encoding="utf-8") as file:
        saved_features = json.load(file)

    assert loaded_model is not None
    assert saved_features == feature_names


def test_train_final_model_rejects_duplicate_columns(tmp_path):
    X = pd.DataFrame(
        [[1, 2], [3, 4]],
        columns=["feature_a", "feature_a"]
    )
    y = pd.Series([10, 20])

    with pytest.raises(ValueError, match="Duplicate feature columns"):
        train_final_model(
            X, y, ["feature_a", "feature_b"], tmp_path
        )


def test_train_final_model_rejects_duplicate_feature_names(tmp_path):
    X = pd.DataFrame({
        "feature_a": [1, 2],
        "feature_b": [3, 4],
    })
    y = pd.Series([10, 20])

    with pytest.raises(ValueError, match="Duplicate feature names"):
        train_final_model(
            X, y, ["feature_a", "feature_a"], tmp_path
        )


def test_train_final_model_rejects_feature_order_mismatch(tmp_path):
    X = pd.DataFrame({
        "feature_a": [1, 2],
        "feature_b": [3, 4],
    })
    y = pd.Series([10, 20])

    with pytest.raises(ValueError, match="Feature names do not match"):
        train_final_model(
            X, y, ["feature_b", "feature_a"], tmp_path
        )


def test_train_final_model_rejects_missing_values(tmp_path):
    X = pd.DataFrame({
        "feature_a": [1, np.nan],
        "feature_b": [3, 4],
    })
    y = pd.Series([10, 20])

    with pytest.raises(ValueError, match="Missing values"):
        train_final_model(
            X, y, ["feature_a", "feature_b"], tmp_path
        )


def test_train_final_model_rejects_different_row_counts(tmp_path):
    X = pd.DataFrame({
        "feature_a": [1, 2, 3],
        "feature_b": [4, 5, 6],
    })
    y = pd.Series([10, 20])

    with pytest.raises(ValueError, match="different row counts"):
        train_final_model(
            X, y, ["feature_a", "feature_b"], tmp_path
        )


def test_predict_sales_clips_negative_predictions():
    X = pd.DataFrame({"feature": [0, 1, 2]})
    y = np.array([-10, -20, -30])

    from sklearn.linear_model import LinearRegression

    model = LinearRegression()
    model.fit(X, y)

    predictions = predict_sales(model, X)

    assert np.all(predictions >= 0)
    assert len(predictions) == len(X)
