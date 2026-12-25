# Explainable AI – Model Interpretation Report

## 1. Objective

The objective of this stage was to understand why the selected sales forecasting model produces particular predictions.

SHAP (SHapley Additive exPlanations) was used to explain both global model behaviour and individual predictions.

The selected model is Version 2 Linear Regression, trained using 564 observations and 18 features.

## 2. SHAP Methodology

A SHAP LinearExplainer was used with all 564 observations as the background dataset.

The SHAP additivity property was verified:

Prediction = Base Value + Sum of SHAP Contributions

The maximum absolute difference between the reconstructed predictions and actual raw model predictions was approximately 3.64 × 10⁻¹².

This confirmed that the SHAP explanations correctly reconstructed the model outputs.

## 3. Global Feature Importance

Grouped mean absolute SHAP importance:

| Feature Group | Importance |
|---|---:|
| Month | 3,939.14 |
| Region | 1,235.95 |
| Time Trend | 538.10 |
| Previous Month Sales | 285.20 |
| Category | 248.52 |

Month was the most influential feature group, followed by Region.

The model relies strongly on seasonal patterns, particularly November, September and December.

The coefficient ranking broadly agrees with the SHAP ranking for the most influential individual features. However, coefficients describe effects per unit change, whereas SHAP describes contributions to individual predictions.

## 4. Local Explanations

Three observations were examined.

### East Technology – October 2017

- Base value: $4,047.81
- Predicted sales: $6,700.24
- Actual sales: $22,939.79
- Underprediction: $16,239.55

October seasonality, time trend, previous-month sales and East region contributed positively. However, the model substantially underestimated actual sales.

### West Office Supplies – November 2017

- Base value: $4,047.81
- Predicted sales: $9,653.42
- Actual sales: $6,978.95
- Overprediction: $2,674.47

November seasonality was the largest positive contributor, followed by West region, time trend and previous-month sales.

### Central Furniture – February 2014

- Base value: $4,047.81
- Raw prediction: -$307.68
- Actual sales: $439.31
- Displayed prediction: $0.00

Negative contributions from time trend and previous-month sales helped produce a negative raw prediction. The deployment function clipped this result to zero.

## 5. Dependence Analysis

Previous-month sales showed a positive linear relationship with its SHAP contribution.

Its coefficient was +0.109, meaning an additional $1,000 in previous-month sales increases the forecast by approximately $109, holding other features constant.

The time-trend feature also showed a positive linear relationship.

Its coefficient was +45.816, meaning a one-unit increase in the time trend increases the forecast by approximately $45.82, holding other features constant.

These patterns are consistent with the selected Linear Regression model.

## 6. Linear Regression vs Random Forest

An exploratory Random Forest model was trained using:

- 200 estimators
- Maximum depth of 4
- Random state of 42

TreeExplainer was used to calculate SHAP values.

The maximum additivity difference was approximately 4.00 × 10⁻¹¹.

Both models identified seasonal and regional information as important. However, their rankings differed:

- Linear Regression ranked November first.
- Random Forest ranked time trend first.
- Linear Regression showed a straight-line relationship for previous-month sales.
- Random Forest showed a nonlinear relationship.

This comparison was exploratory and did not change the selected model.

## 7. Plain-Language Explanation Module

A reusable explanation module was developed in `src/explain.py`.

It contains:

- `group_shap_contributions()`
- `explain_prediction()`

The module groups individual SHAP contributions into Region, Category, Month, Time Trend and Previous Month Sales.

It generates readable explanations containing the raw forecast, base value, largest upward drivers and largest downward drivers.

Grouped contributions are checked to ensure that they preserve the original prediction.

## 8. Limitations

1. SHAP explains model behaviour, not causal relationships.
2. Correlated features can make contribution allocation difficult to interpret.
3. One-hot encoded features represent categories relative to omitted reference categories.
4. Explanations depend on the selected background dataset.
5. The model does not contain individual order information, customer-level demand or other external factors. It therefore cannot explain unexpected high-value orders.
6. Negative raw predictions are clipped to zero for deployment. SHAP explains the raw model output, not the clipped display value.

## 9. Testing

The explainability module was tested using pytest.

Results:

- Contribution reconciliation test: Passed
- Plain-language explanation test: Passed
- Invalid top_k validation test: Passed
- Complete project test suite: 11 passed

## 10. Conclusion

SHAP provided a way to understand both the overall behaviour of the sales forecasting model and the contributions behind individual forecasts.

The analysis showed that seasonality and region are the most influential feature groups.

The local explanations demonstrated how positive and negative contributions combine to produce individual predictions.

The reusable explanation module provides a foundation for integrating explainable AI into the future Streamlit business decision platform.