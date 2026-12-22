# Machine Learning Problem Definition

## 1. Problem Statement

The objective is to develop a monthly sales forecasting model that predicts future sales for each Region × Category combination using historical retail sales data.

The model will initially use Linear Regression and will be compared against simple forecasting baselines.

## 2. Prediction Target

- **Target variable:** Monthly Sales.
- **Granularity:** Region × Category.
- **Number of regions:** 4.
- **Number of categories:** 3.
- **Total time series:** 12.
- **Historical period:** January 2014 to December 2017.
- **Total monthly observations:** 576 (48 months × 12 series).

## 3. Intended Users and Business Decision

The intended users are regional sales managers.

The forecasts are intended to support:
- Planning inventory and stock requirements.
- Allocating staff according to expected demand.
- Identifying upcoming periods of higher or lower sales.
- Supporting regional and category-level planning.

The prediction horizon is one month ahead.

## 4. Candidate Features

Only information available before the target month begins will be used.

| Feature | Description |
|---|---|
| Month | Calendar month number (1–12) |
| t | Time trend measured in months since January 2014 |
| prev_month_sales | Sales from the previous month within the same Region × Category series |
| Region | Geographic sales region |
| Category | Product category |

## 5. Data Leakage Prevention

Features calculated using information from the same month as the prediction target will not be used.

In particular, Profit, Quantity and Discount from the target month are excluded because they would not be known before that month begins.

The previous month's sales will be calculated separately within each Region × Category series to prevent information from one series leaking into another.

## 6. Dataset Suitability and Limitations

The dataset contains 48 months of historical observations, representing only four annual seasonal cycles.

Although this is sufficient for an exploratory forecasting experiment, it is limited for reliable long-term forecasting.

Additional limitations include:
- Only four years of historical data.
- No external variables such as holidays, pricing changes, promotions or marketing expenditure.
- Potential changes in customer behaviour and business conditions.
- Limited observations for evaluating seasonal patterns.

Therefore, this experiment should be considered an exploratory baseline rather than a production-ready forecasting system.

## 7. Evaluation Strategy

The dataset will be divided chronologically:

- Training: January 2014 to December 2016.
- Testing: January 2017 to December 2017.

The model will be evaluated using Mean Absolute Error (MAE).

Three baseline methods will be compared:

1. Naive forecast: Previous month's sales.
2. Seasonal naive forecast: Sales from the same month in the previous year.
3. Series mean: Historical training-period average for each Region × Category series.

## 8. Success Criterion

The Linear Regression model should outperform the seasonal-naive baseline on the 2017 test period by a meaningful margin.

If it does not, the result will be documented honestly, and the seasonal-naive model will remain the stronger benchmark.

## 9. Initial Model

The first predictive model will use Linear Regression.

Its performance will be evaluated using training and testing MAE, with particular attention to seasonal peaks in November and December 2017.