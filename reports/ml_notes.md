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