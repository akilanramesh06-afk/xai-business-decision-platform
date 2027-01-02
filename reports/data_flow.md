# Data Flow Documentation

## 1. Overview

The XAI Business Decision Platform transforms raw retail transaction data into validated analytical datasets, business intelligence dashboards, monthly sales forecasts, explainability outputs, and rule-based business recommendations.

The architecture separates data preparation, analytical processing, machine learning, business rules, and application presentation into dedicated modules.

## 2. End-to-End Data Flow

```text
                Raw Superstore Dataset
                         |
                         v
                 src/clean.py
              Data Cleaning and Validation
                         |
                         v
             data/clean/superstore_clean.csv
                         |
              +----------+----------+
              |                     |
              v                     v
        MySQL Database         Python Analytics
              |                     |
              v                     v
       SQL Business Analysis   src/metrics.py
              |                src/insights.py
              |                src/discount_bands.py
              |                     |
              v                     v
       Power BI Dashboard      Feature Engineering
                              src/features.py
                              src/time_index.py
                                     |
                                     v
                              Model Training
                               src/train.py
                                     |
                                     v
                              Sales Forecasting
                               src/forecast.py
                                     |
                                     v
                              SHAP Explainability
                             src/explainability.py
                              src/explain.py
                                     |
                                     v
                              Business Rules
                                src/rules.py
                                     |
                                     v
                            Recommendations
                           src/recommendations.py
                                     |
                                     v
                            Streamlit Application
                               app/app.py
                                     |
                   +-----------------+----------------+
                   |                 |                |
                   v                 v                v
               Analytics         Prediction      Recommendations
                   |                 |                |
                   +-----------------+----------------+
                                     |
                                     v
                          Business Decision Support
```

## 3. Data Sources and Preparation

### 3.1 Raw Dataset

- Dataset: Sample Superstore.
- Format: CSV.
- Input path: `data/raw/Sample - Superstore.csv`
- Contains transaction-level sales, profit, quantity, discount, customer, product, geographical, and shipping information.

The original dataset contains 9,994 records and 21 columns.

### 3.2 Data Cleaning and Validation

**Module:** `src/clean.py`

Main functions:

| Function | Responsibility |
|---|---|
| `load_raw()` | Loads the original CSV dataset |
| `iqr_bounds()` | Calculates interquartile range boundaries |
| `iqr_outliers()` | Identifies outlier rows |
| `validate()` | Checks data-quality and business constraints |
| `clean_data()` | Performs cleaning and feature preparation |
| `save_clean()` | Saves the cleaned dataset |

The cleaning pipeline includes:
- Date conversion and validation.
- Data type checks.
- Missing and invalid value checks.
- Derived time-based features.
- Shipping duration calculation.
- Loss-making transaction identification.
- Extreme-value identification.
- Business-rule validation.

**Output:** `data/clean/superstore_clean.csv`

### 3.3 Database Loading

**Module:** `src/load_to_mysql.py`

The cleaned dataset is loaded into the MySQL database `superstore_db`.

The relational database supports structured business analysis using customer, product, order, and transaction information.

SQL analysis is maintained in the `sql/` directory.

## 4. Python Analytics

The cleaned dataset is processed through dedicated Python modules.

| Module | Main functions | Responsibility |
|---|---|---|
| `src/data.py` | `load_data()` | Loads analytical data |
| `src/metrics.py` | `summary_kpis()`, `region_metrics()`, `category_metrics()`, `state_metrics()`, `subcategory_metrics()`, `discount_band_metrics()` | Calculates business metrics |
| `src/discount_bands.py` | `add_discount_band()` | Creates discount-band classifications |
| `src/insights.py` | `build_insights()` | Generates data-driven business insights |
| `src/visualise.py` | `plot_discount_loss_rate()`, `plot_sales_seasonality()`, `plot_subcategory_profitability()`, `plot_central_state_profitability()`, `plot_product_pareto()` | Generates analytical visualisations |

These modules support the identification of sales trends, profitability differences, discount-related losses, and regional performance patterns.

## 5. Forecasting Pipeline

The forecasting pipeline prepares monthly sales observations across Region-Category combinations.

### 5.1 Feature Engineering

**Module:** `src/features.py`

| Function | Responsibility |
|---|---|
| `build_monthly_panel()` | Aggregates transaction data into a monthly panel |
| `add_features()` | Creates forecasting features |
| `time_split()` | Separates training and testing periods |
| `build_training_matrix()` | Prepares model input features |

**Module:** `src/time_index.py`

- `calculate_time_index()` calculates a numerical time index from dates.

### 5.2 Model Training

**Module:** `src/train.py`

| Function | Responsibility |
|---|---|
| `train_linear_regression_v2()` | Trains the Version 2 Linear Regression model |
| `train_final_model()` | Trains and saves the final model |
| `predict_sales()` | Generates model predictions |

### 5.3 Model Validation

**Module:** `src/validate.py`

- `rolling_origin_validate()` performs chronological rolling-origin validation.

**Module:** `src/evaluate.py`

- `evaluate()` calculates forecast evaluation metrics.

### 5.4 Forecast Generation

**Module:** `src/forecast.py`

| Function | Responsibility |
|---|---|
| `load_artifacts()` | Loads trained model artifacts |
| `make_feature_rows()` | Prepares feature rows for forecasting |
| `forecast_next_month()` | Generates next-month sales forecasts |

**Module:** `src/build_error_profile.py`

- `build_profile()` builds the historical error profile.
- `make_model()` creates the model used in the error-profile workflow.

The forecast outputs are consumed by the Prediction page and the business recommendation process.

## 6. Explainable AI

The project uses SHAP to interpret the behaviour of the forecasting model.

### 6.1 SHAP Calculations

**Module:** `src/explainability.py`

| Function | Responsibility |
|---|---|
| `build_shap_background()` | Prepares background data |
| `get_shap_explainer()` | Creates the SHAP explainer |
| `calculate_shap_explanation()` | Calculates local feature contributions |
| `calculate_global_shap_importance()` | Calculates global feature importance |

### 6.2 Explanation Formatting

**Module:** `src/explain.py`

- `group_shap_contributions()` groups feature contributions.
- `explain_prediction()` formats a prediction explanation.
- `money()` formats monetary values.

The explainability results help users understand which model features contribute to individual predictions and overall model behaviour.

SHAP explanations describe model behaviour and do not establish causal relationships.

## 7. Business Rules and Recommendations

### 7.1 Business Rules

**Module:** `src/rules.py`

| Function | Rule | Purpose |
|---|---|---|
| `rule_r1_loss_subcategory()` | R1 | Identifies loss-making sub-categories with significant sales |
| `rule_r2_discount_exposure()` | R2 | Identifies discount bands with high loss rates |
| `rule_r3_unprofitable_state()` | R3 | Identifies states with negative margins and significant sales |
| `rule_r4_high_revenue_low_profit()` | R4 | Identifies high-revenue sub-categories with low positive margins |
| `rule_r5_forecast_change()` | R5 | Identifies significant forecast changes |

`run_all_rules()` executes the applicable business rules.

### 7.2 Recommendation Generation

**Module:** `src/recommendations.py`

- `build_forecast_metrics()` prepares forecast-related business metrics.
- `generate_recommendations()` generates recommendations from business metrics and rule outputs.

Recommendations include supporting evidence, severity classifications, and suggested management actions.

## 8. Streamlit Application Architecture

The Streamlit application is launched through `app/app.py`.

### 8.1 Main Application and Shared Services

| File | Main functions | Responsibility |
|---|---|---|
| `app/app.py` | `sidebar()`, `main()` | Application setup, sidebar filters, and page navigation |
| `app/services.py` | `get_data()`, `recommendations()`, `get_cached_shap_explainer()`, `get_shap_background_cached()`, `apply_filters()` | Shared data, recommendation, SHAP, caching, and filtering services |
| `app/ui.py` | `setup()`, `brand()`, `header()`, `kpi_cards()`, `recommendation_card()`, `money()`, `percentage()` | Reusable interface components |
| `app/charts.py` | `show()`, `monthly_trend()`, `horizontal_bar()`, `regional_performance()` | Reusable chart components |

### 8.2 Application Pages

Each page is implemented in a separate module under `app/views/`.

| File | Main function | Page |
|---|---|---|
| `home.py` | `home()` | Home |
| `overview.py` | `overview()` | Business Overview |
| `sales_analytics.py` | `sales_analytics()` | Sales Analytics |
| `product_analysis.py` | `product_analysis()` | Product Analysis |
| `regional_analysis.py` | `regional_analysis()` | Regional Analysis |
| `recommendations.py` | `recommendations_page()` | Recommendations |
| `prediction.py` | `prediction_page()` | Prediction |
| `explainability.py` | `explainable_ai_page()` | Explainable AI |

The Home page also contains `_build_insights()`, which prepares its page-level insights.

### 8.3 Application Output

The application combines:
- Business KPIs and analytical summaries.
- Interactive sales and profitability visualisations.
- Product and regional analysis.
- Rule-based recommendations.
- Monthly sales forecasts.
- Global and local SHAP explanations.

## 9. Power BI Dashboard

Power BI provides a separate business intelligence interface using the project's relational data model.

The dashboard supports:
- Executive-level business KPIs.
- Sales performance and trends.
- Product profitability analysis.
- Regional performance analysis.
- Product-level detail.
- Data validation and reconciliation.

The Power BI dashboard complements the Streamlit application by providing structured reporting and interactive business analysis.

## 10. Testing and Verification

Automated tests are maintained in the `tests/` directory and executed using Pytest.

Testing covers:
- Data quality and validation.
- Business metrics and analytics.
- Forecast generation and validation.
- Model prediction behaviour.
- Business-rule boundaries.
- Recommendation logic.
- SHAP functionality.
- Dashboard behaviour and application components.
- Test integrity.

Dataset-dependent tests use pytest markers so they can be skipped when the required local datasets are unavailable.

The latest full-dataset verification completed with 180 passing tests and 85% total coverage.

The independent fresh-clone test run completed with 127 passed, 53 skipped, and zero failures.

## 11. Data Integrity and Reconciliation

The project validates the original dataset against the cleaned dataset and analytical outputs.

Key reconciliation values:

| Metric | Verified value |
|---|---:|
| Transaction records | 9,994 |
| Total sales | $2,297,200.86 |
| Total profit | $286,397.02 |
| Quantity | 37,873 |
| Loss-making records | 1,871 |
| Distinct orders | 5,009 |

Additional reconciliation details are documented in `reports/reconciliation.md`.

## 12. Final Outputs

The pipeline produces two primary user-facing outputs:

1. **Power BI Dashboard:** Business intelligence reporting and structured performance analysis.
2. **Streamlit Application:** Interactive analytics, forecasting, explainability, and business recommendations.

Supporting outputs include cleaned datasets, trained model artifacts, validation reports, and analytical visualisations.

## 13. Limitations

- Forecast accuracy varies between individual Region-Category combinations and aggregate sales.
- Historical forecasting performance does not guarantee future accuracy.
- SHAP explanations describe model behaviour rather than causality.
- Business recommendations depend on the configured rules and available historical data.
- Raw and cleaned datasets are not included in the GitHub repository.
