# Day 14 – Model Improvement Experiment Plan

## 1. Objective

The objective is to investigate whether a small, controlled set of improvements can produce a more accurate monthly sales forecasting model than the existing Version 2 Linear Regression model.

Model selection will use chronological validation results only. The 2017 period will be reserved for one final evaluation after the model has been selected.

Keeping Version 2 is an acceptable outcome if none of the candidate models satisfies the predefined improvement criteria.

## 2. Validation Strategy

Rolling-origin validation will be used.

- Validation period: February–December 2016.
- Training will be refitted monthly.
- Each validation month will use only observations from earlier months.
- Training must contain at least 24 usable monthly observations per Region-Category series.
- January 2016 is excluded because only 23 usable training observations are available after the previous-month feature requirement.
- No 2017 observations will be used during model selection.

The same eligible validation months will be used when comparing candidates wherever their feature availability permits.

## 3. Evaluation Metrics

### Primary Metric

Series-level Mean Absolute Error (MAE), averaged across the eligible validation months.

Lower MAE indicates better forecasting performance.

### Secondary Metric

Total-level Weighted Absolute Percentage Error (WAPE).

This measures forecasting error after aggregating predictions across all Region-Category series for each month.

## 4. Candidate Models

A maximum of six candidates will be evaluated.

| Model | Description |
|---|---|
| M0 | Version 2 Linear Regression baseline |
| M1 | Ridge Regression with alpha values 0.1, 1, 10, 100, 1000 |
| M2 | Version 2 with an additional three-month rolling sales feature |
| M3 | Version 2 with a 12-month lag feature |
| M4 | Version 2 with a log-transformed target |
| M5 | Random Forest Regressor with maximum depth 4 |

All candidates will use fixed random states where applicable.

Feature matrices and categorical dummy columns will be constructed consistently to prevent training and validation column mismatches.

## 5. Model Selection Rule

M0 Version 2 will be the reference model.

A candidate can replace Version 2 only if:

1. Its average validation series-level MAE improves by more than 3% compared with M0.
2. Its total-level validation WAPE is no worse than M0.

The model with the lowest primary MAE will be selected among candidates satisfying both conditions.

If no candidate satisfies both conditions, Version 2 will remain the selected model.

The selection rule will not be modified after examining model results.

## 6. Final Test Strategy

The 2017 period will be reserved for final testing.

After selecting the model using validation results:

- Fit the selected model using data from 2014–2016.
- Generate predictions for 2017.
- Evaluate series-level MAE and total-level WAPE.
- Report the final results, including any deterioration compared with the earlier Version 2 benchmark.

The 2017 results will not be used to change the selected model.

## 7. Model Saving

After final evaluation, the selected model will be refitted using the complete available 2014–2017 dataset.

The trained model will be saved at:

`models/sales_model.joblib`

The ordered feature list will be saved at:

`models/features.json`

The saved feature order must be preserved when generating predictions in the future application.

## 8. Reproducibility

The experiment will record:

- Candidate model configuration.
- Feature definitions.
- Validation MAE.
- Validation WAPE.
- Failed experiments and reasons.
- Final selection decision.
- 2017 test performance.

No model will be selected using the final test results.