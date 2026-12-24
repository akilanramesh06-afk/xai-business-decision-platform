
import pandas as pd

from src.evaluate import evaluate

def rolling_origin_validate(panel, features, make_model, months):
    """
    Perform monthly rolling-origin validation.

    Parameters
    ----------
    panel : pandas.DataFrame
        Monthly Region-Category sales panel.

    features : list
        Ordered list of feature column names.

    make_model : callable
        Function that returns a fresh, unfitted model.

    months : list
        Validation months to evaluate.

    Returns
    -------
    pandas.DataFrame
        Predictions for every eligible validation observation.
    """

    data = panel.copy()

    data["MonthDate"] = pd.to_datetime(data["MonthDate"])

    results = []

    for validation_month in months:

        validation_month = pd.Timestamp(validation_month)

        # Only use observations strictly before validation month.
        train = data[data["MonthDate"] < validation_month].copy()

        # Select the current validation month.
        valid = data[data["MonthDate"] == validation_month].copy()

        if valid.empty:
            raise ValueError(
                f"No validation observations for {validation_month}"
            )

        # Ensure every series has at least 24 training observations.
        series_counts = train.groupby(
            ["Region", "Category"]
        ).size()

        if series_counts.empty or series_counts.min() < 24:
            raise ValueError(
                f"Insufficient training history for {validation_month}"
            )

        # Leakage assertion.
        assert train["MonthDate"].max() < validation_month

        # Ensure feature columns exist.
        missing_features = [
            col for col in features
            if col not in data.columns
        ]

        if missing_features:
            raise ValueError(
                f"Missing features: {missing_features}"
            )

        X_train = train[features]
        y_train = train["Sales"]

        X_valid = valid[features]
        y_valid = valid["Sales"]

        # Create and fit a fresh model for this fold.
        model = make_model()
        model.fit(X_train, y_train)

        predictions = model.predict(X_valid)

        # Prevent negative sales predictions.
        predictions = predictions.clip(min=0)

        fold_results = valid[
            ["MonthDate", "Region", "Category", "Sales"]
        ].copy()

        fold_results["Predicted_Sales"] = predictions
        fold_results["Validation_Month"] = validation_month

        results.append(fold_results)

    if not results:
        raise ValueError("No validation results were generated.")

    return pd.concat(results, ignore_index=True)