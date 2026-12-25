# Day 14: Model Improvement and Selection

## 1. Objective

The objective of Day 14 was to investigate controlled improvements to the Version 2 Linear Regression sales forecasting model.

Candidate models were evaluated using rolling-origin validation. Model selection was based on validation performance rather than the reserved 2017 test data.

The primary evaluation metric was series-level Mean Absolute Error (MAE), with total-level Weighted Absolute Percentage Error (WAPE) as the secondary metric.

## 2. Validation Strategy

- Validation period: February–December 2016.
- Forecasting approach: Rolling-origin validation with monthly model refitting.
- Minimum training history: 24 usable observations per Region-Category series.
- Primary metric: Series-level MAE.
- Secondary metric: Total-level WAPE.
- Final test period: 2017, reserved for evaluation after model selection.

At each validation month, the model was trained using observations strictly before that month.

### Validation window adjustment

Some feature-engineered candidates had fewer usable historical observations because their additional lag or rolling features required more historical data.

M2, which uses a three-month rolling average, was evaluated from May–December 2016. M0 and Ridge were rerun over this same period to enable a common-window comparison.

M3, which uses a 12-month lag, was excluded because it did not achieve the required 24 training observations per series during any eligible 2016 validation month.

## 3. Candidate Models

| Candidate | Description |
|---|---|
| M0 | Version 2 Ordinary Least Squares baseline |
| M1 | Ridge Regression with alpha values 0.1, 1, 10, 100 and 1000 |
| M2 | Version 2 features with a three-month rolling sales average |
| M3 | Version 2 features with a 12-month sales lag |
| M4 | Version 2 with a log-transformed target |
| M5 | Random Forest with 200 estimators and maximum depth 4 |

All candidates used the same underlying monthly Region-Category forecasting problem.

## 4. Full-Window Validation Results

The following candidates were evaluated over February–December 2016.

| Model | MAE | Total WAPE |
|---|---:|---:|
| M0 - Version 2 OLS | 2,048.44 | 19.41% |
| Ridge alpha=0.1 | 2,045.51 | 19.53% |
| Ridge alpha=1 | 2,028.09 | 19.90% |
| Ridge alpha=10 | 2,039.39 | 18.97% |
| Ridge alpha=100 | 2,323.68 | 27.14% |
| Ridge alpha=1000 | 2,484.65 | 31.02% |
| M4 - Log target | 2,071.59 | 24.81% |
| M5 - Random Forest | 2,281.20 | 18.12% |

Ridge alpha=1 achieved the lowest MAE among the full-window candidates. However, its improvement over M0 was approximately 0.995%, below the required improvement threshold of more than 3%.

Ridge alpha=10 achieved a lower WAPE than M0, but its MAE improvement was only approximately 0.44%.

Random Forest achieved the lowest WAPE in this comparison, but its MAE was substantially higher than M0.

## 5. Common-Window Comparison

To compare models with different feature-history requirements, M0, Ridge alpha=1, M2 and M5 were evaluated over the common May–December 2016 period.

| Model | MAE | Total WAPE |
|---|---:|---:|
| M0 - Version 2 OLS | 2,172.96 | 19.20% |
| Ridge alpha=1 | 2,153.10 | 19.07% |
| M2 - Rolling 3-month | 2,160.87 | 19.04% |
| M5 - Random Forest | 2,427.07 | 17.42% |

Ridge alpha=1 achieved the lowest MAE in the common-window comparison, but improved on M0 by only approximately 0.91%.

M2 produced slightly lower WAPE than M0 but had higher MAE.

M5 achieved the lowest WAPE, but its MAE was approximately 11.7% higher than M0.

Therefore, none of these candidates satisfied the model-switching criteria.

## 6. Excluded Candidate: M3

M3 introduced a 12-month lag feature.

The first 12 observations of each Region-Category series could not be used because the corresponding historical sales values were unavailable.

During the 2016 validation period, its minimum training observations per series increased from 13 in February to 23 in December.

The minimum requirement was 24 observations per series.

M3 was therefore excluded from validation. Its predictive performance remains unknown and it was not classified as an unsuccessful model.

## 7. Model Selection Criteria

The pre-registered selection rule required:

1. More than 3% improvement in series-level MAE compared with M0.
2. Total-level WAPE no worse than M0.
3. Selection based on validation results, without using the reserved 2017 test period.

No evaluated alternative satisfied both performance conditions.

## 8. Selected Model

**Selected candidate: M0 - Version 2 Ordinary Least Squares.**

Version 2 OLS was retained because none of the alternative models achieved the required improvement in the primary metric while maintaining acceptable secondary performance.

Ridge alpha=1 was the strongest alternative by MAE, but its improvement was insufficient to justify replacing the baseline.

Random Forest achieved better aggregate WAPE but performed worse on series-level MAE.

The selected model is therefore Version 2 OLS, subject to the final 2017 evaluation.

## 9. Limitations

- The dataset contains only 48 months of historical observations.
- The rolling-origin validation period is limited to 2016.
- Some candidate models required shorter validation windows due to feature-history constraints.
- The 12-month lag candidate could not meet the minimum training-history requirement.
- Aggregate WAPE and series-level MAE can favour different models.
- Validation results do not guarantee the same performance on future data.

## 10. Next Steps

1. Freeze the selected model configuration and feature list.
2. Evaluate the selected model on the reserved 2017 test period once.
3. Document final test performance.
4. Refit the selected model using all available historical observations.
5. Save the trained model as `models/sales_model.joblib`.
6. Save the ordered feature list as `models/features.json`.
7. Implement the final training function in `src/train.py`.
## 11. Final 2017 Test Evaluation

After model selection, Version 2 Ordinary Least Squares was evaluated using rolling-origin testing across January–December 2017.

The model was refitted monthly using observations available before each forecast month. The previous month's actual sales were available as a lag feature, consistent with the one-month-ahead forecasting setup.

A total of 144 predictions were generated across 12 Region-Category series and 12 months.

### 11.1 Series-Level Metrics

| Metric | Result |
|---|---:|
| MAE | 2,301.7568 |
| MSE | 12,172,913.4018 |
| RMSE | 3,488.9702 |
| R² | 0.2971 |
| WAPE | 45.2054% |
| Bias | -8.2759% |

### 11.2 Total-Level Metrics

| Metric | Result |
|---|---:|
| MAE | 10,840.9088 |
| MSE | 191,495,767.8495 |
| RMSE | 13,838.1996 |
| R² | 0.7117 |
| WAPE | 17.7425% |
| Bias | -8.2759% |

### 11.3 Annual Sales Comparison

| Metric | Result |
|---|---:|
| Actual 2017 Sales | $733,215.26 |
| Predicted 2017 Sales | $672,535.05 |
| Prediction Error | -$60,680.20 |
| Annual Percentage Error | -8.28% |

The model underpredicted total annual sales by approximately 8.28%.

### 11.4 Monthly Error Analysis

The strongest monthly predictions occurred in September, July and March, with absolute percentage errors of approximately 1.00%, 1.24% and 2.00%, respectively.

The largest percentage errors occurred in January (37.64%), August (31.68%) and October (31.07%).

November had the largest absolute monthly prediction error, approximately $24,200.

The results indicate that the model captured some monthly sales patterns accurately but struggled with several months of higher sales.

### 11.5 Interpretation and Limitations

The total-level WAPE of 17.74% was substantially lower than the series-level WAPE of 45.21%.

This indicates that the model performed better at predicting aggregate monthly sales than individual Region-Category sales.

The negative bias of -8.28% indicates an overall tendency to underpredict sales.

The series-level R² of 0.2971 also indicates that substantial variation in individual series-level sales remains unexplained.

The model should therefore be treated as a baseline forecasting component rather than a highly accurate predictor of every individual Region-Category combination.

The final test results are reported without further model tuning. The selected Version 2 OLS configuration was retained.

## 12. Deployment Preparation

Following final evaluation, the selected Version 2 OLS model is to be refitted using all available historical observations.

The trained estimator will be saved as:

`models/sales_model.joblib`

The ordered feature names will be saved separately as:

`models/features.json`

These files will support consistent feature construction and future inference.
### Evaluation Protocol Disclosure

The original Day 14 experiment plan specified a fixed-window evaluation: train the model using observations from 2014–2016 and predict the full 2017 evaluation period.

The notebook also performed a second evaluation using monthly rolling-origin refitting. Under this protocol, the model is retrained each month using all observations available before that forecast month.

The rolling-origin results were reported as the primary Day 14 evaluation, but this was a deviation from the original evaluation protocol.

#### Comparison of Evaluation Protocols

| Metric | Fixed training window | Rolling monthly refit |
|---|---:|---:|
| Series MAE | 2,278.45 | 2,301.76 |
| Total MAE | 10,662.41 | 10,840.91 |
| Total WAPE | 17.45% | 17.74% |
| Bias | -10.52% | -8.28% |

The results differ by approximately 1%, and neither evaluation changes the selected model.

The fixed-window protocol is the one specified in the original plan. The rolling-origin protocol was also reported because it evaluates a practical monthly forecasting workflow in which new observations become available and the model is retrained.

Both results are retained for transparency. They should not be treated as identical evaluation protocols.
### Ridge Regression Scaling Limitation

The Ridge Regression experiments were performed using raw, unscaled input features.

The feature magnitudes differed considerably. For example, previous-month sales values were measured in thousands, whereas one-hot encoded categorical features were binary.

Because Ridge Regression applies a penalty to model coefficients, differences in feature scale can affect the amount of regularisation applied to individual coefficients.

Consequently, the experiment only establishes that unscaled Ridge Regression did not outperform the baseline sufficiently to satisfy the predefined model-selection rule.

A scaled Ridge Regression pipeline could produce different results. This remains an exploratory possibility and does not change the original model selection.