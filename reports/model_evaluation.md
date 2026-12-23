
# Model Evaluation Report

## 1. Objective

The objective of this evaluation is to compare forecasting models, measure prediction errors, identify underfitting and overfitting, and select a suitable model using historical validation data.

The evaluation uses monthly Superstore sales data grouped by Region and Category.

The dataset contains:
- 576 monthly panel observations.
- 12 Region-Category combinations.
- 48 months of historical data.
- 420 training observations.
- 144 testing observations from 2017.

## 2. Evaluation Metrics

Six evaluation metrics were used:

| Metric | Purpose |
|---|---|
| MAE | Average absolute prediction error |
| MSE | Average squared prediction error |
| RMSE | Penalises larger prediction errors |
| R² | Measures explained variation |
| WAPE | Absolute error relative to actual sales |
| Bias | Measures systematic overprediction or underprediction |

Positive bias indicates overprediction, while negative bias indicates underprediction.

## 3. Series-Level Model Evaluation

The following results were obtained using the 2017 test dataset.

| Model | MAE | RMSE | R² | WAPE | Bias |
|---|---:|---:|---:|---:|---:|
| Naive | 3426.00 | 4838.34 | -0.35 | 67.28% | 1.80% |
| Seasonal Naive | 2912.09 | 4378.72 | -0.11 | 57.19% | -16.91% |
| Series Mean | 2859.40 | 4220.03 | -0.03 | 56.16% | -27.53% |
| Version 1 | 2377.91 | 3610.77 | 0.25 | 46.70% | -11.46% |
| Version 2 | 2278.45 | 3505.72 | 0.29 | 44.75% | -10.52% |

Version 2 achieved the lowest series-level MAE and WAPE.

The negative R² values for the baseline models indicate poor predictive performance compared with the overall mean benchmark. Pooled R² should be interpreted cautiously because the dataset contains different Region-Category sales levels.

RMSE is larger than MAE for every model, indicating the presence of larger individual prediction errors.

## 4. Total-Level Model Evaluation

Predictions were aggregated by month before calculating total-level metrics.

| Model | MAE | RMSE | R² | WAPE | Bias |
|---|---:|---:|---:|---:|---:|
| Naive | 24148.23 | 28048.46 | -0.18 | 39.52% | 1.80% |
| Seasonal Naive | 15467.89 | 18985.70 | 0.46 | 25.32% | -16.91% |
| Series Mean | 22165.90 | 30777.87 | -0.43 | 36.28% | -27.53% |
| Version 1 | 12008.06 | 16677.82 | 0.58 | 19.65% | -11.46% |
| Version 2 | 10662.41 | 14185.87 | 0.70 | 17.45% | -10.52% |

Version 2 achieved the best total-level performance, with an MAE of $10,662.41 and WAPE of 17.45%.

Its total-level MAE was approximately 11.21% lower than Version 1.

Both regression models showed negative bias, indicating systematic underprediction.

## 5. Residual Analysis

Version 2 residuals were analysed using predicted-versus-actual plots, monthly residual distributions, and residuals over time.

### 5.1 Predicted vs Actual

The scatter plot showed that predictions were reasonably closer to actual values for lower and moderate sales observations.

However, several high-sales observations were substantially underpredicted.

### 5.2 Residuals by Month

Residual distributions varied across months.

Several months showed negative median residuals, while others showed positive median residuals. Large negative outliers indicated difficulty predicting unusually high sales observations.

### 5.3 Residuals Over Time

Residuals fluctuated above and below zero throughout 2017, with no clear continuous time-dependent trend.

Some large negative errors occurred in particular region-month combinations, especially in East and West.


### 5.4 Per-Series WAPE

The following table shows forecasting errors across all 12 Region-Category combinations.

| Region | Category | WAPE |
|---|---|---:|
| South | Technology | 69.90% |
| East | Technology | 65.67% |
| South | Furniture | 53.49% |
| Central | Technology | 47.48% |
| East | Furniture | 41.36% |
| Central | Office Supplies | 41.01% |
| West | Technology | 40.37% |
| West | Office Supplies | 38.93% |
| Central | Furniture | 38.89% |
| West | Furniture | 35.63% |
| East | Office Supplies | 34.28% |
| South | Office Supplies | 32.58% |

Technology accounts for three of the four highest-WAPE series. South Technology is the hardest series to predict, with a WAPE of 69.90%.

Office Supplies accounts for three of the four lowest-WAPE series. South Office Supplies is the easiest series to predict, with a WAPE of 32.58%.

This suggests that forecasting difficulty varies substantially by product category and region.

### 5.5 Five Largest Underpredictions

| Month | Region | Category | Actual Sales | Predicted Sales | Residual |
|---|---|---|---:|---:|---:|
| Oct 2017 | East | Technology | 22939.79 | 5623.92 | -17315.88 |
| Mar 2017 | West | Technology | 20351.68 | 6118.43 | -14233.25 |
| Nov 2017 | East | Technology | 22584.22 | 9441.77 | -13142.45 |
| Aug 2017 | West | Office Supplies | 14860.29 | 3928.02 | -10932.27 |
| Jan 2017 | Central | Office Supplies | 12704.29 | 1824.79 | -10879.50 |

The largest underprediction occurred in East Technology in October 2017, where actual sales exceeded predicted sales by approximately $17,315.88.

Several of the largest errors involve Technology, particularly in East and West. This indicates that the model struggles with some high-sales observations in these series.


### 5.6 Sales Variability Analysis

The coefficient of variation (CV) was calculated for all 12 Region-Category
series to examine the relationship between monthly sales variability
and forecasting error.

CV = (Standard Deviation / Mean) × 100

The analysis showed a positive association between CV and WAPE.

Across all 12 series, the Spearman rank correlation was 0.77 (p ≈ 0.003),
while the Pearson correlation was 0.86.

When Technology series were excluded, the Spearman correlation across
the remaining eight series was 0.55 (p ≈ 0.16). This relationship was
not statistically significant at the 5% level.

These results suggest that greater sales variability is associated with
higher forecasting error across the complete set of series. However,
the relationship is weaker and less conclusive among non-Technology
series alone.

Correlation does not establish causation. Further transaction-level
analysis would be needed to investigate whether occasional high-value
transactions contribute to the observed variability.

## 6. Underfitting and Overfitting Analysis

Four models with increasing complexity were compared.

| Model | Training MAE | Testing MAE |
|---|---:|---:|
| A - Series Mean | 2345.32 | 2859.40 |
| B - Series + Trend | 2252.42 | 2872.43 |
| C - Version 2 | 1823.99 | 2278.45 |
| D - Series × Month | 1461.90 | 2371.80 |

Model D has the largest training-to-testing MAE gap at approximately 62.2%. Its 144 interaction features fitted on 420 training observations create a more complex model, and its testing MAE is worse than Version 2. This provides evidence of possible overfitting.

Models A, B, and C also have training-to-testing gaps. However, a gap alone does not prove overfitting. Even the simple Series Mean baseline has a gap of approximately 21.9%. The difference can partly reflect changes in the sales distribution between the training and testing periods, including sales growth.

Version 2 achieves the lowest testing MAE of the four models. Its advantage is its stronger testing performance, not proof that it has no generalisation error.


## 7. Walk-Forward Validation

Two expanding-window validation folds were used.

- 2015 validation: trained on 2014 data.
- 2016 validation: trained on 2014 and 2015 data.

| Model | 2015 MAE | 2016 MAE | Average MAE |
|---|---:|---:|---:|
| Naive | 2645.41 | 3151.14 | 2898.27 |
| Seasonal Naive | 2319.63 | 2543.36 | 2431.50 |
| Series Mean | 2174.75 | 2423.96 | 2299.35 |
| Version 1 | 3157.19 | 2089.96 | 2623.57 |
| Version 2 | 4550.02 | 1938.01 | 3244.02 |


### Investigation of the 2015 Regression Fold

The 2015 validation fold produced unusually high errors for both regression models.

Version 2 achieved a validation MAE of $4,550.02, while Version 1 achieved $3,157.19.

The Version 2 training feature matrix contained 18 columns but had a matrix rank of 17, indicating one linearly dependent feature dimension.

A likely explanation is the relationship between the time index and calendar month during the first training fold. Since only February–December 2014 observations were available, the time index and calendar month were perfectly related.

Additionally, the Version 2 residual analysis showed positive mean residuals in all 12 validation months, indicating systematic overprediction throughout 2015.

These findings suggest that the first validation fold is a difficult and potentially poorly conditioned setting for the regression models. Therefore, its results should be interpreted alongside the 2016 validation and independent 2017 test results.

Version 1 remains the better regression model across the two-fold historical average, while Version 2 performs better in 2016 and 2017.

The 2015 training fold contained only February–December 2014 observations.

The Month and t features had a Pearson correlation of 1.0, and the relationship t = Month - 1 held for every training observation. Consequently, the feature matrix had 18 columns but a rank of only 17, indicating one linearly dependent feature dimension.

January 2015 was also an unseen calendar-month category during training.

These conditions make the first regression validation fold poorly conditioned and explain why its results should be interpreted cautiously. Both regression models also overpredicted in every month of the 2015 validation period.



## 8. Business Interpretation

For this project, a provisional total-level WAPE tolerance of 20% is considered acceptable for exploratory monthly stock planning.

Version 2 achieved a total-level WAPE of 17.45%, meeting this provisional threshold.

However, its series-level WAPE was 44.75%, suggesting that it should not be relied upon for detailed regional staffing or category-level allocation decisions without further improvement.

The tolerance is an illustrative project assumption and should be confirmed with business stakeholders.

## 9. Limitations

1. The test period contains only 12 months.
2. The dataset covers approximately four years of historical observations.
3. The models use limited explanatory variables.
4. External factors such as promotions, holidays, market changes, and economic conditions are not included.
5. High-sales observations are frequently underpredicted.
6. Individual Region-Category predictions have considerably higher errors than aggregate predictions.
7. The forecasting approach uses one-step-ahead lagged observations and assumes previous-month actual sales are available.
8. Walk-forward validation covers only two historical folds.

## 10. Final Conclusion

Version 2 achieved the best 2017 testing performance, with a series-level MAE of $2,278.45 and total-level WAPE of 17.45%.

However, historical walk-forward validation favoured Version 1 among the regression models, while the Series Mean baseline achieved the lowest average validation MAE overall.

The difference between historical validation and 2017 testing performance highlights the importance of temporal validation and independent testing.

Further improvements should focus on seasonal behaviour, high-sales observations, regional differences, and additional business-related features.

## Final Model Selection

The Series Mean baseline achieved the lowest average validation MAE across both historical folds at $2,299.35.

Among the regression models, Version 1 achieved a lower average validation MAE of $2,623.57 compared with Version 2 at $3,244.02.

However, the 2015 regression fold was affected by a rank-deficient feature matrix, a previously unseen January category, and systematic overprediction across all validation months.

Version 2 performed better in both the 2016 validation period and the independent 2017 test period.

Therefore, Version 2 is a reasonable candidate for the final regression model, provided its limitations are clearly documented. The Series Mean baseline should remain as a benchmark.

The final choice should be treated as provisional because the model has been evaluated on a limited historical dataset.

## Final Model Selection

The Series Mean baseline achieved the lowest average validation MAE across
the two historical folds at $2,299.35.

Among the regression models, Version 1 achieved a lower average validation
MAE of $2,623.57 compared with Version 2 at $3,244.02.

However, the 2015 regression fold was affected by a rank-deficient feature
matrix, an unseen January category, and systematic overprediction across
all validation months. This makes the 2015 comparison difficult to interpret
as a straightforward comparison of model generalisation.

Version 2 performed better in the 2016 validation period and the 2017 test
period. The 2017 result was used as supporting evidence after the 2015
fold diagnosis; therefore, 2017 should not be described as an untouched
test set used exclusively for final evaluation.

Version 2 is selected as the provisional final regression candidate.
The Series Mean baseline remains an important benchmark. This decision
should be revisited using a validation rule defined before examining
the next evaluation results.
### Predefined Validation Rule

A validation fold is eligible only when the training data contains
at least 24 months of historical observations for each Region-Category
series.

Models will be compared using the same eligible chronological folds.
The primary selection metric will be MAE, with WAPE and Bias used
as supporting metrics.

The validation rule will be fixed before model results are examined.
The best-performing model will be selected using the average MAE
across eligible folds.