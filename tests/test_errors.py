import json

import joblib
import numpy as np
import pytest
from sklearn.linear_model import LinearRegression

import src.data as data_module
from src.errors import DataError, ModelError
from src.forecast import load_artifacts


def test_load_data_missing_file(monkeypatch, tmp_path):
    missing_file = tmp_path / "missing.csv"
    monkeypatch.setattr(data_module, "DATA_FILE", missing_file)

    with pytest.raises(DataError, match="Dataset not found"):
        data_module.load_data()


def test_load_data_missing_required_column(monkeypatch, tmp_path):
    file_path = tmp_path / "incomplete.csv"

    file_path.write_text(
        "Order Date,Ship Date,Region,Category,Sales\n"
        "2014-01-01,2014-01-03,West,Technology,100\n",
        encoding="utf-8",
    )

    monkeypatch.setattr(data_module, "DATA_FILE", file_path)

    with pytest.raises(DataError, match="Missing required columns"):
        data_module.load_data()


def test_load_data_wrong_shape(monkeypatch, tmp_path):
    file_path = tmp_path / "wrong_shape.csv"

    columns = [
        "Order Date", "Ship Date", "Region",
        "Category", "Sales", "Profit",
    ]

    import pandas as pd

    frame = pd.DataFrame(
        [["2014-01-01", "2014-01-03", "West",
          "Technology", 100, 20]],
        columns=columns,
    )

    # Include all 29 columns while keeping only one row.
    for index in range(23):
        frame[f"Extra_{index}"] = 0

    frame.to_csv(file_path, index=False)

    monkeypatch.setattr(data_module, "DATA_FILE", file_path)

    with pytest.raises(DataError, match="Unexpected dataset shape"):
        data_module.load_data()


def test_load_artifacts_missing_model(tmp_path):
    with pytest.raises(ModelError, match="Model not found"):
        load_artifacts(tmp_path)


def test_load_artifacts_missing_features(tmp_path):
    model = LinearRegression()
    model.fit([[1, 2]], [3])

    joblib.dump(model, tmp_path / "sales_model.joblib")

    with pytest.raises(ModelError, match="Feature file not found"):
        load_artifacts(tmp_path)


def test_load_artifacts_feature_count_mismatch(tmp_path):
    model = LinearRegression()
    model.fit([[1, 2]], [3])

    joblib.dump(model, tmp_path / "sales_model.joblib")

    with (tmp_path / "features.json").open("w", encoding="utf-8") as file:
        json.dump(["feature_one"], file)

    with pytest.raises(ModelError, match="feature count does not match"):
        load_artifacts(tmp_path)

def test_load_artifacts_corrupted_model(tmp_path):
    model_path = tmp_path / "sales_model.joblib"
    features_path = tmp_path / "features.json"

    model_path.write_text("invalid model data", encoding="utf-8")
    features_path.write_text(
        '["feature_one"]',
        encoding="utf-8"
    )

    with pytest.raises(ModelError, match="Could not load model artifacts"):
        load_artifacts(tmp_path)


@pytest.mark.parametrize("features", [[], "invalid", None, {}])
def test_load_artifacts_invalid_features(tmp_path, features):
    model = LinearRegression()
    model.fit([[1, 2]], [3])

    joblib.dump(model, tmp_path / "sales_model.joblib")

    with (tmp_path / "features.json").open("w", encoding="utf-8") as file:
        json.dump(features, file)

    with pytest.raises(ModelError, match="non-empty list"):
        load_artifacts(tmp_path)


def test_load_artifacts_duplicate_features(tmp_path):
    model = LinearRegression()
    model.fit([[1, 2]], [3])

    joblib.dump(model, tmp_path / "sales_model.joblib")

    with (tmp_path / "features.json").open("w", encoding="utf-8") as file:
        json.dump(["feature_one", "feature_one"], file)

    with pytest.raises(ModelError, match="Duplicate feature names"):
        load_artifacts(tmp_path)