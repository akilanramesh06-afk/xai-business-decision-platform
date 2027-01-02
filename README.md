# XAI Business Decision Platform

An Explainable AI-powered business decision-support platform that analyses retail sales data, identifies profitability drivers, forecasts monthly sales, and generates evidence-based business recommendations.

The project combines Python analytics, MySQL database design, machine learning, SHAP explainability, Power BI dashboards, and an interactive Streamlit application.

---

## 1. Project Overview

Retail businesses generate large volumes of transaction data, but sales figures alone do not explain changes in profitability or identify where managers should investigate.

This project develops an Explainable AI Business Decision Support Platform to help analyse retail performance, investigate profitability issues, understand machine learning predictions, and explore potential business actions.

### Key capabilities

- Data cleaning and validation using Python.
- Relational database design and SQL business analysis using MySQL.
- Exploratory data analysis and business metrics.
- Monthly sales forecasting using machine learning.
- SHAP-based model explainability.
- Interactive Power BI dashboards.
- Eight-page Streamlit decision-support application.
- Rule-based business recommendations supported by measurable conditions.
- Automated testing and data validation.

## 2. Project Objectives

1. Clean, preprocess, and validate retail transaction data.
2. Design a structured relational database using MySQL.
3. Perform exploratory data analysis and SQL business analysis.
4. Identify factors associated with low profitability.
5. Develop and evaluate monthly sales forecasting models.
6. Apply explainability techniques to interpret model predictions.
7. Build interactive business intelligence and decision-support interfaces.
8. Generate rule-based recommendations using measurable business conditions.

## 3. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python 3.14.5 |
| Data Analysis | Pandas 3.1.2, NumPy 2.5.5 |
| Visualisation | Matplotlib, Seaborn, Plotly 6.3.1 |
| Database | MySQL |
| Database Connectivity | SQLAlchemy 2.1.10, PyMySQL 1.2.4 |
| Machine Learning | Scikit-learn 1.10.0 |
| Explainable AI | SHAP 0.54.1 |
| Application | Streamlit 1.68.0 |
| Testing | Pytest 9.2.0 |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |
| Business Intelligence | Microsoft Power BI |

Exact dependency versions are maintained in `requirements.txt`.

## 4. Dataset

The project uses the Sample Superstore retail transaction dataset.

| Attribute | Value |
|---|---:|
| Original records | 9,994 |
| Original columns | 21 |
| Cleaned columns | 29 |
| Historical period | 2014–2017 |
| Date range | 2014-01-03 to 2017-12-30 |
| Missing values | 0 |

### Important features

- Order Date and Ship Date
- Customer ID and Customer Name
- Segment
- Region, State, and City
- Category and Sub-Category
- Sales
- Quantity
- Discount
- Profit

### Derived features

- Year
- Month
- Month Name
- Order Month
- Order Month Date
- Shipping Days
- Is Loss
- Is Extreme Value

### Product counting definitions

Two product-counting methods are used:

- **1,862 unique Product IDs:** Used in the Streamlit application.
- **1,894 unique Product ID–Product Name combinations:** Used in SQL and Power BI analysis.

The difference is caused by Product IDs associated with multiple product names in the source dataset. These counts represent different grouping definitions.

### Dataset attribution

The dataset was downloaded from Kaggle:

- Dataset: [Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- Contributor: Vivek Chowdhury (`vivek468`)
- Original source acknowledged in the dataset description: Tableau.
- Dataset file: `Sample - Superstore.csv`

The raw and cleaned datasets are not included in this repository. Users should obtain the dataset from its source and comply with its applicable terms. The project's source-code licence does not automatically apply to the dataset.

## 5. Project Architecture

The project follows a staged data analytics and machine learning architecture.

```text
              Raw Superstore Dataset
                        |
                        v
              Data Cleaning (Pandas)
                        |
                        v
                 Data Validation
                        |
                        v
             Cleaned Superstore Data
                        |
            +-----------+-----------+
            |                       |
            v                       v
       MySQL Database        Python Analytics
            |                       |
            v              +--------+--------+
      SQL Business          |                 |
       Analysis             v                 v
                     Exploratory       Feature Engineering
                      Analysis               |
                                             v
                                    Monthly Forecasting
                                             |
                                             v
                                     SHAP Explainability
                                             |
                                             v
                                   Business Decision Support
                                      /             \
                                     v               v
                                Power BI         Streamlit
                                Dashboard       Application
                                                    |
                                      +-------------+-------------+
                                      |                           |
                                      v                           v
                                Business KPIs                 Forecasts
                                      |                           |
                                      +-------------+-------------+
                                                    |
                                                    v
                                         Rule-Based Recommendations
```

See [Data Flow Documentation](reports/data_flow.md) for the detailed implementation and module responsibilities.

## 6. Data Cleaning and Validation

The original dataset was processed using Pandas.

### Cleaning operations

- Loaded the original CSV dataset.
- Inspected data types and missing values.
- Converted date columns into datetime format.
- Created derived time-based features.
- Calculated shipping duration.
- Identified loss-making transactions.
- Identified extreme values for further analysis.
- Validated important business rules.

### Validation results

| Validation Rule | Violations |
|---|---:|
| Ship Date earlier than Order Date | 0 |
| Sales less than or equal to zero | 0 |
| Quantity less than or equal to zero | 0 |
| Discount outside the 0–1 range | 0 |
| Profit greater than Sales | 0 |
| Invalid Order ID length | 0 |

**Result:** 9,994 records retained with zero violations across the implemented validation rules.

### Key dataset metrics

| Metric | Value |
|---|---:|
| Total Records | 9,994 |
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Loss-Making Records | 1,871 |
| Overall Profit Margin | 12.47% |

## 7. MySQL Database Design

The project includes a MySQL database design using the `superstore_db` database.

The original transaction table is named `sales`. The database was also designed around four normalised relational tables:

| Table | Description |
|---|---|
| customers | Customer details and customer segments |
| products | Product information and classifications |
| orders | Order dates, shipping information, and customer references |
| order_items | Transaction-level sales, quantity, discount, and profit |

### Database relationships

- One customer can have multiple orders.
- One order can contain multiple order items.
- One product can appear in multiple order items.

Foreign key constraints maintain referential integrity.

### Normalisation validation

The documented normalisation checks preserved:

- 9,994 transaction records.
- Total sales of $2,297,200.86.
- Total profit of $286,397.02.
- Zero missing product references.
- Zero missing order references.

A surrogate product key was used to preserve distinct Product ID and Product Name combinations.

**Verification note:** The SQL scripts and database design are included in the repository. Live MySQL execution and end-to-end reconciliation remain pending independent verification.

## 8. SQL Business Analysis

Eight analytical SQL queries were developed.

| Query | Business Analysis |
|---|---|
| 1 | Sales and profit by customer segment |
| 2 | Top 10 products by total sales |
| 3 | Monthly revenue and month-over-month growth |
| 4 | Regional sales, profit, and revenue contribution |
| 5 | Top 3 most profitable products per category |
| 6 | Customers without loss-making transactions |
| 7 | Sub-category profitability classification |
| 8 | Monthly cumulative sales using a running total |

### SQL concepts applied

- INNER JOIN
- Common Table Expressions (CTEs)
- GROUP BY and aggregate functions
- Window functions
- LAG()
- ROW_NUMBER()
- PARTITION BY
- EXISTS and NOT EXISTS
- CASE statements
- Running totals

SQL scripts are available in the `sql/` directory.

## 9. Exploratory Data Analysis and Business Insights

### Regional performance

- West generated the highest regional sales at $725,457.82.
- Central had the lowest regional profit margin at 7.92%.
- West had a profit margin of 14.94%.

### Customer segment performance

- Consumer customers generated the highest total sales.
- Home Office customers had the highest profit margin at 14.03%.

### Product performance

- Canon imageCLASS 2200 was the highest-selling product by revenue in the top-products analysis.
- Tables, Bookcases, and Supplies were loss-making sub-categories.
- Furniture had a substantially lower profit margin than Technology and Office Supplies.
- High sales do not necessarily indicate high profitability.

### Discount analysis

Higher discount levels were associated with substantially higher loss rates in the analysed dataset.

### Monthly sales performance

- The dataset contains 48 months of sales history.
- November 2017 recorded the highest monthly sales at approximately $118,447.82.
- Cumulative sales reached $2,297,200.86 by December 2017.

These findings describe the analysed dataset and should not be treated as universal retail conclusions.

## 10. Power BI Business Intelligence Dashboard

An interactive Power BI dashboard was developed for business intelligence and retail performance analysis.

### Data model

The documented model contains five primary tables and one dedicated measures table:

- `fact_order_items`
- `dim_orders`
- `dim_customers`
- `dim_products`
- `Calendar`
- `_Measures`

### Dashboard pages

| Page | Purpose |
|---|---|
| Executive Summary | Overall sales, profit, margin, and business KPIs |
| Sales Performance | Monthly sales trends and year-over-year comparisons |
| Product Analysis | Category and sub-category profitability |
| Regional Analysis | Regional sales and profit comparisons |
| Product Details | Product-level drill-through analysis |
| Sales Tooltip | Additional contextual information |
| Data Validation | Reconciliation and data quality checks |

### Key dashboard metrics

| KPI | Value |
|---|---:|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Profit Margin | 12.47% |
| Total Transactions | 9,994 |
| Total Orders | 5,009 |
| Loss Transactions | 1,871 |
| Loss Rate | 18.72% |
| Average Order Value | $458.61 |

### Dashboard screenshots

**Executive Summary**

![Power BI Executive Summary](reports/figures/dashboard_executive_summary.png)

**Sales Performance**

![Power BI Sales Performance](reports/figures/dashboard_sales_performance.png)

**Product Analysis**

![Power BI Product Analysis](reports/figures/dashboard_product_analysis.png)

**Regional Analysis**

![Power BI Regional Analysis](reports/figures/dashboard_regional_analysis.png)

The Power BI file is available at `powerbi/Superstore_Business_Model.pbix`.

**Verification note:** The dashboard assets and documented metrics are included in the project. A fresh live Power BI refresh and independent cross-tool reconciliation remain pending.

## 11. Machine Learning: Monthly Sales Forecasting

A monthly sales forecasting workflow was developed to predict sales across 12 Region–Category combinations using historical Superstore transaction data.

### Dataset preparation

The original transaction data was aggregated into a monthly Region–Category panel.

| Attribute | Value |
|---|---:|
| Monthly observations | 576 |
| Region–Category combinations | 12 |
| Historical period | 2014–2017 |
| Training observations | 420 |
| 2017 test observations | 144 |

Feature engineering included:

- Month and time index.
- Previous-month sales.
- One-hot encoded Region.
- One-hot encoded Category.
- One-hot encoded Month.
- Seasonal naive forecasting baseline.

Rows without previous-month sales were excluded from model training.

### Models compared

1. Naive Forecast
2. Seasonal Naive Forecast
3. Series Mean Baseline
4. Linear Regression Version 1
5. Linear Regression Version 2

Version 2 uses Ordinary Least Squares regression with 18 engineered features, including categorical encodings and historical sales information.

### Fixed-window 2017 evaluation

| Model | Series-Level MAE | Total-Level MAE |
|---|---:|---:|
| Naive | $3,426.00 | $24,148.23 |
| Seasonal Naive | $2,912.09 | $15,467.89 |
| Series Mean | $2,859.40 | $22,165.90 |
| Version 1 | $2,377.91 | $12,008.06 |
| Version 2 | $2,278.45 | $10,662.41 |

Version 2 achieved the lowest test MAE among these five evaluated models on the 2017 test period.

## 12. Model Improvement and Evaluation

A systematic comparison of six candidate approaches was performed.

| Model | Description |
|---|---|
| M0 | Version 2 Linear Regression |
| M1 | Ridge Regression |
| M2 | Linear Regression with rolling 3-month sales |
| M3 | Linear Regression with 12-month lag |
| M4 | Log-target Linear Regression |
| M5 | Random Forest Regressor |

Models were evaluated using historical monthly rolling-origin validation. Each validation fold used only observations available before the forecast month.

A minimum of 24 training observations per Region–Category series was required.

No alternative satisfied the predefined improvement criteria over the baseline. Version 2 was retained as the provisional final regression candidate.

### Evaluation protocol comparison

Two evaluation protocols are reported separately.

**Fixed training window**

Training on 2014–2016 and evaluating the 2017 test period:

| Metric | Series-Level | Total-Level |
|---|---:|---:|
| MAE | $2,278.45 | $10,662.41 |
| RMSE | $3,505.72 | $14,185.87 |
| WAPE | 44.75% | 17.45% |
| R² | 0.29 | 0.70 |
| Bias | -10.52% | -10.52% |

**Monthly rolling refit**

Retraining monthly using observations available before each forecast month:

| Metric | Series-Level | Total-Level |
|---|---:|---:|
| MAE | $2,301.76 | $10,840.91 |
| RMSE | $3,488.97 | $13,838.20 |
| WAPE | 45.21% | 17.74% |
| R² | 0.2971 | 0.7117 |
| Bias | -8.28% | -8.28% |

The two WAPE values represent different evaluation protocols, not contradictory results.

### Annual sales comparison: monthly rolling refit

| Metric | Value |
|---|---:|
| Actual sales | $733,215.26 |
| Predicted sales | $672,535.05 |
| Prediction error | -$60,680.20 |
| Percentage error | -8.28% |

### Model limitations

- Individual Region–Category forecasts have higher percentage errors than aggregate forecasts.
- The model showed an overall underprediction bias during the 2017 evaluation.
- Linear Regression may not capture complex nonlinear relationships or sudden changes in sales patterns.
- Forecasts depend on the historical features available to the model.
- Historical validation performance does not guarantee future forecasting accuracy.
- Model selection remains provisional given the limited historical period and validation results.

Detailed results are available in:

- `reports/model_evaluation.md`
- `reports/model_improvement.md`

## 13. Explainable AI Using SHAP

The project integrates SHAP (SHapley Additive exPlanations) to explain how the selected Linear Regression model generates monthly sales forecasts.

### Key capabilities

- Global SHAP feature importance.
- Grouped feature contributions across Month, Region, Category, Time Trend, and Previous Month Sales.
- Local explanations for individual predictions.
- SHAP dependence plots.
- Cached SHAP explainer and background data.
- Interactive explainability analysis through Streamlit.

### Explainability results

Global SHAP analysis identified:

1. Month as the most influential feature group.
2. Region as the second most influential feature group.
3. Time Trend, Previous Month Sales, and Category as additional contributors.

SHAP additivity was verified, with a maximum prediction difference of approximately `3.64e-12`.

### Selected visualisations

![SHAP Global Importance](reports/figures/day15_shap_global_importance.png)

![SHAP Beeswarm](reports/figures/day15_shap_beeswarm.png)

![Grouped SHAP Importance](reports/figures/global_shap_grouped_importance.png)

### Implementation

- `src/explainability.py`: reusable SHAP explanation and importance functions.
- `src/explain.py`: additional explainability implementation.
- `tests/test_explain.py`: explainability tests.
- `reports/explainability.md`: detailed report.
- `reports/figures/`: generated SHAP visualisations.
- `notebooks/day15_explainability.ipynb`: explainability experiments.

SHAP explanations describe model behaviour, not causal relationships.

## 14. Streamlit Business Decision-Support Application

The project includes an interactive Streamlit application designed to help business managers explore retail performance, analyse profitability, review forecasts, understand model predictions, and evaluate rule-based recommendations.

### Application pages

| Page | Features |
|---|---|
| Home | Executive summary, business KPIs, insights, dataset scope, and methodology |
| Business Overview | Sales, profit, margin, loss rate, monthly trends, and regional performance |
| Sales Analytics | Monthly and annual trends, growth, segment and shipping-mode analysis |
| Product Analysis | Product profitability, discount analysis, and product comparisons |
| Regional Analysis | Region-category profitability, state margins, and discount comparisons |
| Recommendations | Rule-based recommendations, severity, evidence, and suggested actions |
| Prediction | Monthly forecasts, region/category selection, and what-if exploration |
| Explainable AI | Global feature importance, local SHAP explanations, and grouped contributions |

### Global filters

Shared sidebar filters for Year, Region, and Category are available on:

- Business Overview
- Sales Analytics
- Product Analysis
- Regional Analysis

Other pages use the complete historical dataset where appropriate and provide their own selectors when required.

### Business rules

| Rule | Description |
|---|---|
| R1 | Loss-making sub-categories with significant sales |
| R2 | Discount bands with high loss rates |
| R3 | States with negative margins and significant sales |
| R4 | High-revenue sub-categories with low positive margins |
| R5 | Significant forecast changes requiring review |

The current dataset produces 12 recommendations across R1–R4. R5 is not triggered by the current forecast.

### Forecasting and explainability

The application uses the shared Version 2 OLS forecasting model implemented in `src/forecast.py`.

The Prediction page provides:

- Overall January 2018 sales forecast.
- Region- and category-specific forecasts.
- What-if exploration.
- Indicative historical residual ranges.
- Forecast validation information.

The Explainable AI page provides:

- Global SHAP feature importance.
- Grouped feature contributions.
- Local explanations for selected forecasts.
- Interpretation of factors influencing predictions.

Historical residual ranges are empirical estimates, not guaranteed prediction intervals.

### Application screenshots

**Home**

![Streamlit Home](reports/figures/app_home.png)

**Business Overview**

![Streamlit Business Overview](reports/figures/app_business_overview.png)

**Sales Analytics**

![Streamlit Sales Analytics](reports/figures/app_sales_analytics.png)

**Product Analysis**

![Streamlit Product Analysis](reports/figures/app_product_analysis.png)

**Regional Analysis**

![Streamlit Regional Analysis](reports/figures/app_regional_analysis.png)

**Recommendations**

![Streamlit Recommendations](reports/figures/app_recommendations.png)

**Prediction**

![Streamlit Prediction](reports/figures/app_prediction.png)

**Explainable AI**

![Streamlit Explainable AI](reports/figures/app_explainable_ai.png)

### Application architecture

| File | Responsibility |
|---|---|
| `app/app.py` | Application entry point and navigation |
| `app/services.py` | Data loading, caching, recommendations, SHAP services, and filtering |
| `app/ui.py` | Reusable interface components and KPI formatting |
| `app/charts.py` | Reusable dashboard charts |
| `app/views/home.py` | Executive summary and business insights |
| `app/views/overview.py` | Business Overview |
| `app/views/sales_analytics.py` | Monthly and annual sales analysis |
| `app/views/product_analysis.py` | Product profitability and discount analysis |
| `app/views/regional_analysis.py` | Regional and state-level analysis |
| `app/views/recommendations.py` | Recommendation interface |
| `app/views/prediction.py` | Forecasting interface |
| `app/views/explainability.py` | SHAP explainability interface |

## 15. Testing and Verification

The project uses Pytest for automated testing.

### Latest full local test results

| Result | Count |
|---|---:|
| Tests passed | 180 |
| Tests failed | 0 |
| Code coverage | 85% |

### Fresh-clone verification

A fresh clone without the excluded datasets produced:

| Result | Count |
|---|---:|
| Tests passed | 127 |
| Tests skipped | 53 |
| Tests failed | 0 |

Dataset-dependent tests are skipped when the required local datasets are unavailable.

### Additional verification

- Python syntax validation using `compileall`.
- Data-quality and raw-data reconciliation tests.
- Forecast validation and test-integrity checks.
- Business-rule boundary tests.
- Mutation testing detected all three deliberately injected defects.
- GitHub Actions Python Tests and Coverage workflow passed.

### Running tests

```powershell
python -m pytest -v -p no:unraisableexception
```

### Python syntax validation

```powershell
python -m compileall -q app src tests
```

## 16. Repository Structure

```text
xai-business-decision-platform/
│
├── .github/workflows/
│   └── tests.yml
├── .streamlit/
│   └── config.toml
│
├── app/
│   ├── app.py
│   ├── charts.py
│   ├── services.py
│   ├── ui.py
│   └── views/
│       ├── explainability.py
│       ├── home.py
│       ├── overview.py
│       ├── prediction.py
│       ├── product_analysis.py
│       ├── recommendations.py
│       ├── regional_analysis.py
│       └── sales_analytics.py
│
├── models/
│   ├── error_profile.json
│   ├── features.json
│   └── sales_model.joblib
│
├── notebooks/
│   ├── 01_dataset_inspection.ipynb
│   ├── Day4_Exploratory_Data_Analysis.ipynb
│   ├── day2_practice.py
│   ├── day3_indeanalysis.ipynb
│   ├── day3_practice.py
│   ├── day7_EDA.ipynb
│   ├── day8_visualisation.ipynb
│   ├── day12_ml_baseline.ipynb
│   ├── day13_model_evaluation.ipynb
│   ├── day14_model_improvement.ipynb
│   └── day15_explainability.ipynb
│
├── powerbi/
│   └── Superstore_Business_Model.pbix
│
├── reports/
│   ├── figures/
│   ├── architecture.png
│   ├── data_flow.md
│   ├── reconciliation.md
│   ├── model_evaluation.md
│   ├── model_improvement.md
│   ├── explainability.md
│   ├── test_plan.md
│   └── ...
│
├── sql/
│   ├── day5_queries.sql
│   ├── day6_normalisation_queries.sql
│   └── day6_schema.sql
│
├── src/
│   ├── clean.py
│   ├── data.py
│   ├── features.py
│   ├── train.py
│   ├── forecast.py
│   ├── evaluate.py
│   ├── validate.py
│   ├── metrics.py
│   ├── insights.py
│   ├── recommendations.py
│   ├── rules.py
│   ├── explain.py
│   ├── explainability.py
│   ├── visualise.py
│   ├── load_to_mysql.py
│   └── ...
│
├── tests/
│   ├── conftest.py
│   ├── test_analytics.py
│   ├── test_dashboard.py
│   ├── test_data_quality.py
│   ├── test_forecast.py
│   ├── test_forecast_validation.py
│   ├── test_metrics.py
│   ├── test_prediction.py
│   ├── test_raw_reconciliation.py
│   ├── test_rules.py
│   ├── test_train.py
│   └── ...
│
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── journal.md
├── pytest.ini
├── requirements.txt
└── test_environment.py
```

Raw and cleaned datasets are excluded from Git. Local environment files containing credentials must remain private. Model artifacts are tracked separately in the repository.

## 17. Installation and Setup

### Prerequisites

- Python 3.14.5
- Git
- VS Code (recommended)
- MySQL Server and MySQL Workbench (for database integration)

### Step 1: Clone the repository

```powershell
git clone https://github.com/akilanramesh06-afk/xai-business-decision-platform.git
cd xai-business-decision-platform
```

### Step 2: Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a local `.env` file:

```powershell
Copy-Item .env.example .env
```

Configure your local database settings:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=superstore_db
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
```

Keep the actual `.env` file private. Never commit database credentials.

### Step 5: Prepare the dataset

Obtain the [Sample Superstore dataset from Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).

Place the CSV file at:

```text
data/raw/Sample - Superstore.csv
```

Run the cleaning script:

```powershell
python src/clean.py
```

The cleaned dataset will be generated at:

```text
data/clean/superstore_clean.csv
```

### Step 6: Run the Streamlit application

```powershell
python -m streamlit run app/app.py
```

Open the local URL displayed by Streamlit.

### Step 7: Configure MySQL integration (optional)

Create the database:

```sql
CREATE DATABASE superstore_db;
```

After configuring `.env` and generating the cleaned dataset, run:

```powershell
python src/load_to_mysql.py
```

### Step 8: Run automated tests

```powershell
python -m pytest -v -p no:unraisableexception
```

Dataset-dependent tests may be skipped when the required local datasets are unavailable.

## 18. Development Roadmap

| Stage | Work | Status |
|---|---|---|
| 1 | Project definition and architecture | Completed |
| 2 | Python fundamentals and data analysis | Completed |
| 3 | Data cleaning and validation | Completed |
| 4 | MySQL database design and integration | Completed |
| 5 | Exploratory data analysis and visualisation | Completed |
| 6 | Database normalisation and analytical SQL | Completed |
| 7 | Python–MySQL integration | Completed |
| 8 | Advanced analysis and feature engineering | Completed |
| 9 | Machine learning and sales forecasting | Completed |
| 10 | Model improvement and rolling-origin evaluation | Completed |
| 11 | Explainable AI using SHAP | Completed |
| 12 | Power BI dashboard development | Completed |
| 13 | Streamlit decision-support application | Completed |
| 14 | Automated testing and CI | Completed |
| 15 | Documentation and project verification | In progress |

## 19. Future Enhancements

- Explore advanced forecasting algorithms and compare their performance with Linear Regression.
- Improve forecasting accuracy for individual Region–Category combinations.
- Add automated model retraining and performance monitoring.
- Introduce data-quality monitoring pipelines.
- Integrate forecasting outputs into Power BI.
- Complete independent live MySQL and Power BI reconciliation.
- Improve application deployment and production infrastructure.
- Explore additional explainability techniques alongside SHAP.

## 20. Learning Outcomes

This project provides practical experience in:

- Python programming and data manipulation.
- Data cleaning and validation.
- Relational database design and normalisation.
- SQL joins, subqueries, CTEs, and window functions.
- Python–MySQL integration.
- Exploratory data analysis.
- Feature engineering.
- Machine learning and forecasting.
- Model evaluation and chronological validation.
- Explainable AI and SHAP.
- Business intelligence and dashboard development.
- Automated testing and CI.
- Git and GitHub project management.

## 21. Author

**Akilan Ramesh**

Computer Science and Business Systems
SRM University

GitHub: [akilanramesh06-afk](https://github.com/akilanramesh06-afk)

Project: [XAI Business Decision Platform](https://github.com/akilanramesh06-afk/xai-business-decision-platform)

Focus: Data Analytics | Business Intelligence | Machine Learning | Explainable AI
