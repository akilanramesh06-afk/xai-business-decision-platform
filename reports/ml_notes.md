# Day 12: Machine Learning Baseline Results

## 1. Objective

Build a baseline monthly sales forecasting model for each Region × Category combination using the Sample Superstore dataset.

The objective is to predict monthly sales and evaluate whether Linear Regression performs better than simpler forecasting methods.

## 2. Dataset Preparation

- Original cleaned dataset: 9,994 rows.
- Monthly panel: 576 rows.
- Time period: January 2014 to December 2017.
- Regions: 4.
- Categories: 3.
- Monthly series: 12.

The monthly panel contains all 48 months for every Region × Category combination.

After creating previous-month sales features, 12 initial rows were removed, leaving 564 observations.

## 3. Train-Test Split

A chronological split was used:

| Dataset | Rows | Period |
|---|---:|---|
| Training | 420 | February 2014 – December 2016 |
| Testing | 144 | January 2017 – December 2017 |

No random shuffling was performed to prevent future information from entering the training data.

## 4. Features Used

- Month: Calendar month number.
- t: Continuous time trend.
- prev_month_sales: Previous month's sales for the same series.
- Region: One-hot encoded region.
- Category: One-hot encoded product category.

Same-month Profit, Quantity and Discount were excluded to prevent data leakage.

## 5. Baseline Model Comparison

Mean Absolute Error (MAE) was used for evaluation.

| Model | Test MAE |
|---|---:|
| Naive | $3,426.00 |
| Seasonal Naive | $2,912.09 |
| Series Mean | $2,859.40 |
| Linear Regression | **$2,377.91** |

Linear Regression achieved the lowest MAE.

It improved upon the best baseline, Series Mean, by approximately 16.84%.

## 6. Prediction Analysis

The monthly aggregate comparison showed that Linear Regression captured the general upward sales trend but struggled with sudden sales increases.

The three largest monthly aggregate prediction errors were:

| Month | Actual Sales | Predicted Sales | Absolute Error |
|---|---:|---:|---:|
| November 2017 | $118,447.82 | $76,522.15 | $41,925.67 |
| March 2017 | $58,872.35 | $36,508.88 | $22,363.48 |
| September 2017 | $87,866.65 | $66,517.34 | $21,349.31 |

November had the largest aggregate error, with a percentage error of 35.40%.

The model produced zero negative predictions across the 144 test observations.

## 7. Limitations

- The dataset contains only four years of historical observations.
- Only four annual seasonal cycles are available.
- The model struggles to capture sudden monthly sales peaks.
- External factors such as holidays, promotions, market conditions and supply disruptions are not included.
- Linear Regression assumes a relatively simple relationship between the input features and sales.

## 8. Future Improvements

1. Experiment with Random Forest and Gradient Boosting models.
2. Add additional lag features and rolling averages.
3. Explore stronger seasonal features.
4. Include holiday and promotional information if available.
5. Evaluate forecasting performance separately for each Region × Category series.
6. Tune models using time-based validation.

## 9. Conclusion

The Linear Regression model achieved a test MAE of $2,377.91, outperforming all three baseline forecasting methods.

The model captures the general sales trend but struggles with sudden peaks, particularly in November 2017.

It provides a useful initial forecasting benchmark, but further development and validation are required before using it for operational inventory or staffing decisions.
## 10. Additional Model Review and Limitations

### Feature Interpretation

The numeric Month feature assumes a linear relationship between month number and sales. This limits the model's ability to represent seasonal patterns and sudden monthly peaks.

The previous-month sales coefficient was approximately 0.01, indicating that the model made limited use of this feature.

### Forecasting Error at Different Levels

Series-level MAE should be interpreted relative to average actual sales for each Region × Category month.

Total monthly sales forecasting should also be evaluated separately by aggregating predictions across all 12 series.

The total-level comparison between Linear Regression and Seasonal Naive is pending calculation.

### Training and Testing Performance

Training MAE is being calculated to compare training and testing errors and investigate possible overfitting.

### Planned Improvements

1. One-hot encode the Month feature to represent seasonality more flexibly.
2. Compare Linear Regression and Seasonal Naive at the total monthly sales level.
3. Investigate training versus testing MAE.
4. Experiment with more advanced forecasting models.
5. Evaluate both series-level and total-level forecasting performance.
## 11. Model Improvement Experiment: One-Hot Month Encoding

### Objective

Investigate whether treating Month as a categorical feature improves seasonal sales forecasting compared with the original numeric Month representation.

### Version 2 Feature Engineering

The second model uses one-hot encoding for:
- Region
- Category
- Month

The continuous time trend (`t`) and previous-month sales (`prev_month_sales`) were retained.

Both versions used identical training and testing observations.

### Performance Comparison

| Metric | Version 1 | Version 2 |
|---|---:|---:|
| Training MAE | $2,006.26 | $1,823.99 |
| Testing MAE | $2,377.91 | $2,278.45 |
| Total-Level MAE | $12,008.06 | $10,662.41 |

### Results

Version 2 achieved:
- 4.18% improvement in series-level test MAE.
- 11.21% improvement in total-level test MAE.
- Lower training and testing errors than Version 1.

### Interpretation

One-hot encoding Month allows the model to learn separate monthly effects instead of assuming that sales increase or decrease linearly from January to December.

The improvement suggests that categorical month representation captures some seasonal variation more effectively.

Version 2 also achieved lower total-level forecasting error, making it a stronger candidate for monthly business planning.

### Overfitting Observation

The training-to-testing MAE gap increased from $371.65 in Version 1 to $454.46 in Version 2.

Although Version 2 performs better on the test set, the larger gap should be monitored during further model validation.

### Conclusion

Version 2 is the preferred Linear Regression baseline based on the current 2017 holdout evaluation.

Further evaluation is required to establish whether the improvement generalizes to other forecasting periods.
### Total-Level Comparison Against Seasonal Naive

The Version 2 Linear Regression model was also compared against Seasonal Naive using aggregated monthly sales across all 12 Region × Category series.

| Model | Total-Level MAE |
|---|---:|
| Version 2 Linear Regression | $10,662.41 |
| Version 1 Linear Regression | $12,008.06 |
| Seasonal Naive | $15,467.89 |

Version 2 achieved:
- 31.07% lower total-level MAE than Seasonal Naive.
- 11.21% lower total-level MAE than Version 1.

This indicates that Version 2 provides a stronger monthly total-sales forecasting benchmark on the 2017 holdout period.

The result is based on one historical test year and should be validated on additional time periods before operational use.
### November 2017 Forecast Comparison

The one-hot Month model improved the prediction of the November sales peak.

| Metric | Version 1 | Version 2 |
|---|---:|---:|
| Actual Sales | $118,447.82 | $118,447.82 |
| Predicted Sales | $76,522.15 | $90,303.16 |
| Absolute Error | $41,925.67 | $28,144.66 |
| Error Percentage | 35.40% | 23.76% |

Version 2 reduced the November absolute prediction error by approximately $13,781.01, representing a 32.87% reduction compared with Version 1.

Although the improved model captures more of the November sales peak, it still underestimates actual sales by $28,144.66.

This demonstrates that one-hot Month encoding improves seasonal representation but does not completely solve the problem of sudden sales peaks.