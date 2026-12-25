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
### Grouped SHAP Importance

The grouped SHAP analysis shows that Month is the strongest contributor to forecast variation, with a summed mean absolute SHAP importance of approximately 3,939. Region ranks second at approximately 1,236.

Time Trend contributes approximately 538, followed by Previous Month Sales at 285 and Category at 249.

This indicates that the model relies heavily on seasonal and regional patterns when generating forecasts. These values represent summed mean absolute SHAP contributions across individual features within each group. They should not be interpreted as causal effects or percentages of total importance.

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
### What SHAP Adds Beyond Model Coefficients

Model coefficients describe the change in prediction associated with a feature, holding other features constant. Mean absolute SHAP importance measures the average magnitude of a feature's contribution across the dataset.

For a binary one-hot feature with coefficient β, active in a proportion p of observations, under the independent-background SHAP setup used here:

Mean(|SHAP|) = 2 × |β| × p × (1 − p)

Therefore, SHAP importance depends on both coefficient magnitude and how frequently the feature varies.

For example:
- Region_West: coefficient approximately 1,415.20; mean absolute SHAP approximately 530.70.
- Month_11: coefficient approximately 5,194.66; mean absolute SHAP approximately 808.95.

This explains why coefficient rankings and SHAP rankings differ. A feature can have a large coefficient but lower SHAP importance if it is active in relatively few observations. SHAP therefore provides a measure of how much features contribute across the observed dataset, rather than simply ranking coefficient magnitudes.

The SHAP baseline is approximately **$4,047.81**, equal to the average training-set sales prediction for this OLS model and background dataset.

### Grouped SHAP Importance

The grouped SHAP analysis shows the following ranking:

| Feature group | Summed mean absolute SHAP |
|---|---:|
| Month | 3,939 |
| Region | 1,236 |
| Time Trend | 538 |
| Previous Month Sales | 285 |
| Category | 249 |

Month is the strongest contributor to forecast variation, followed by Region. This indicates that the model relies heavily on seasonal and regional patterns.

These values are sums of individual mean absolute SHAP values within each group. They are not percentages of total importance and do not represent causal effects.

### Local Explanations: In-Sample Examples

The deployment model was trained on all 564 observations, including 2017. Therefore, the three local examples in this report are **in-sample explanations**, not independent test-set predictions.

They explain how the fitted model generated its predictions. They should not be used as evidence of out-of-sample forecasting accuracy.

**East – Technology – October 2017**
- Prediction: $6,700.24
- Actual sales: $22,939.79
- Underprediction: $16,239.55

The model substantially underpredicted this observation despite having seen it during training.

**West – Office Supplies – November 2017**
- Prediction: $9,653.42
- Actual sales: $6,978.95
- Overprediction: $2,674.47
- Grouped Month contribution: approximately +$3,084.71.

The grouped Month contribution combines all month indicator contributions. It is the appropriate value to use when communicating the result at the feature-group level.

**Central – Furniture – February 2014**
- Raw model output: -$307.68
- Displayed forecast: $0.00
- Actual sales: $439.31

The raw model output is negative and is clipped to zero by the prediction function. The raw output and displayed forecast must therefore be distinguished.

### Interpretation Limitations

- SHAP explains model behaviour, not causal relationships.
- Correlated features can affect how contributions are distributed.
- Local examples are in-sample explanations because the deployment model was trained on all 564 observations.
- The model cannot account for business factors absent from its input features, such as individual high-value orders or unexpected events.
- Grouped importance is an aggregation of feature-level SHAP values and should not be interpreted as a percentage of total importance.
