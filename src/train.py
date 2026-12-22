
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error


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
