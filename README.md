# XAI Business Decision Platform

An Explainable AI-powered business decision support platform that analyses retail sales data, identifies profitability drivers, forecasts sales, and provides actionable business recommendations.

## 1. Project Overview

Retail businesses generate large volumes of sales data, but transaction records alone do not explain why profitability changes or where managers should investigate.

This project develops an Explainable AI Business Decision Support Platform for retail business managers.

The platform integrates:

- Python-based data cleaning and analytics.
- MySQL relational database design and SQL business analysis.
- Machine learning for monthly sales forecasting.
- Power BI dashboards for business intelligence.
- SHAP-based explainability.
- A Streamlit business decision-support application.
- Rule-based recommendations supported by business metrics.

The objective is to move beyond reporting what happened and help managers understand model predictions, identify potential business problems, and investigate possible actions.

## 2. Project Objectives

1. Clean, preprocess, and validate retail sales data.
2. Design a structured relational database using MySQL.
3. Perform exploratory data analysis and SQL business analysis.
4. Identify factors associated with low profitability.
5. Develop and evaluate machine learning models for sales forecasting.
6. Apply explainability techniques to interpret model predictions.
7. Build interactive business intelligence and decision-support interfaces.
8. Generate rule-based recommendations using measurable business conditions.

## 3. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualisation | Matplotlib, Seaborn, Plotly |
| Database | MySQL |
| Database Connectivity | SQLAlchemy, PyMySQL |
| Machine Learning | Scikit-learn |
| Explainable AI | SHAP |
| Business Intelligence | Power BI |
| Application Interface | Streamlit |
| Testing | Pytest |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## 4. Dataset

**Dataset:** Sample Superstore

The project uses historical retail transaction-level sales data.

| Attribute | Value |
|---|---:|
| Original records | 9,994 |
| Original columns | 21 |
| Cleaned columns | 29 |
| Date range | January 2014 – December 2017 |
| Missing values | 0 |

### Important Features

- Order Date and Ship Date
- Customer ID and Customer Name
- Segment
- Region, State, and City
- Category and Sub-Category
- Sales
- Quantity
- Discount
- Profit

### Derived Features

- Year
- Month
- Month Name
- Order Month
- Order Month Date
- Shipping Days
- Is Loss
- Is Extreme Value

## 5. Project Architecture

The project follows a staged data analytics and machine learning architecture.

```text
Raw Superstore Dataset
         |
         v
Data Cleaning and Validation
         |
         v
MySQL Database and Normalisation
         |
         v
SQL Business Analysis
         |
         v
Python Analytical Layer
         |
         +------------------+
         |                  |
         v                  v
 Exploratory Analysis   Feature Engineering
         |                  |
         +--------+---------+
                  |
                  v
          Sales Forecasting
                  |
                  v
           SHAP Explainability
                  |
                  v
       Business Decision Support
                  |
          +-------+-------+
          |               |
          v               v
      Power BI         Streamlit
       Dashboard       Application
                          |
                          v
                Rule-Based Recommendations
```

## 6. Data Preprocessing and Validation

The original dataset was processed using Pandas.

### Cleaning Operations

- Loaded the original CSV dataset.
- Inspected data types and missing values.
- Converted date columns into datetime format.
- Created derived time-based features.
- Calculated shipping duration.
- Identified loss-making transactions.
- Identified extreme values for further analysis.
- Validated important business rules.

### Validation Results

| Validation Rule | Violations |
|---|---:|
| Ship Date earlier than Order Date | 0 |
| Sales less than or equal to zero | 0 |
| Quantity less than or equal to zero | 0 |
| Discount outside the 0–1 range | 0 |
| Profit greater than Sales | 0 |
| Invalid Order ID length | 0 |

**Result:** 9,994 records retained with zero violations across the implemented validation rules.

### Key Dataset Metrics

| Metric | Value |
|---|---:|
| Total Records | 9,994 |
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Loss-Making Records | 1,871 |
| Overall Profit Margin | 12.47% |

## 7. MySQL Database Design

The original dataset was imported into the `superstore_db` database.

The original transaction table is named `sales`.

The database was normalised into four relational tables:

| Table | Description |
|---|---|
| customers | Customer details and customer segments |
| products | Product information and classifications |
| orders | Order dates, shipping information, and customer references |
| order_items | Transaction-level sales, quantity, discount, and profit |

### Database Relationships

- One customer can have multiple orders.
- One order can contain multiple order items.
- One product can appear in multiple order items.

Foreign key constraints maintain referential integrity.

### Normalisation Validation

| Metric | Original | Normalised |
|---|---:|---:|
| Transaction Records | 9,994 | 9,994 |
| Total Sales | $2,297,200.86 | $2,297,200.86 |
| Total Profit | $286,397.02 | $286,397.02 |

Additional validation:

- Missing product references: 0
- Missing order references: 0
- Joined transaction records: 9,994

A surrogate product key was used to preserve distinct Product ID and Product Name combinations.

**Result:** Normalisation preserved transaction records and financial totals without join fan-out.

## 8. SQL Business Analysis

Eight analytical SQL queries were developed using the normalised database.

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

### SQL Concepts Applied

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

## 9. Exploratory Data Analysis and Business Insights

### Regional Performance

- West generated the highest regional sales at $725,457.82.
- Central had the lowest regional profit margin at 7.92%.
- West had a profit margin of 14.94%.

### Customer Segment Performance

- Consumer customers generated the highest total sales.
- Home Office customers had the highest profit margin at 14.03%.

### Product Performance

- Canon imageCLASS 2200 was the highest-selling product by revenue in the top-products analysis.
- Tables, Bookcases, and Supplies were loss-making sub-categories.
- Furniture had a substantially lower profit margin than Technology and Office Supplies.
- High sales do not necessarily indicate high profitability.

### Discount Analysis

Higher discount levels were associated with substantially higher loss rates in the dataset.

### Monthly Sales Performance

- The dataset contains 48 months of sales history.
- November 2017 recorded the highest monthly sales at approximately $118,447.82.
- Cumulative sales reached $2,297,200.86 by December 2017.

These findings describe the analysed dataset and should not be treated as universal retail conclusions.

## 10. Power BI Business Intelligence Dashboard

An interactive Power BI dashboard was developed using the normalised MySQL database.

### Data Model

- `dim_customers`
- `dim_products`
- `dim_orders`
- `fact_order_items`
- `Calendar`

### Dashboard Pages

| Page | Purpose |
|---|---|
| Executive Summary | Overall sales, profit, margin, and business KPIs |
| Sales Performance | Monthly sales trends and year-over-year comparisons |
| Product Analysis | Category and sub-category profitability |
| Regional Analysis | Regional sales and profit comparisons |
| Product Details | Product-level drill-through analysis |
| Sales Tooltip | Additional contextual information |
| Data Validation | Reconciliation and data quality checks |

### Key Dashboard Metrics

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

The dashboard was reconciled against the original dataset and normalised database.

## 11. Machine Learning: Monthly Sales Forecasting

A forecasting workflow was developed to predict monthly sales across Region-Category combinations.

### Dataset Preparation

The original transaction data was aggregated into a monthly Region-Category panel.

| Attribute | Value |
|---|---:|
| Monthly observations | 576 |
| Region-Category combinations | 12 |
| Historical period | 2014–2017 |
| Training observations | 420 |
| 2017 test observations | 144 |

Feature engineering included:

- Month
- Time index (`t`)
- Previous-month sales (`prev_month_sales`)
- Seasonal naive sales

Rows with missing previous-month sales were excluded from model training.

### Models Compared

1. Naive Forecast
2. Seasonal Naive Forecast
3. Series Mean Baseline
4. Linear Regression Version 1
5. Linear Regression Version 2

Version 2 uses one-hot encoding for Region, Category, and Month.

### Initial 2017 Test Results

| Model | Series-Level MAE | Total-Level MAE |
|---|---:|---:|
| Naive | $3,426.00 | $24,148.23 |
| Seasonal Naive | $2,912.09 | $15,467.89 |
| Series Mean | $2,859.40 | $22,165.90 |
| Version 1 | $2,377.91 | $12,008.06 |
| Version 2 | $2,278.45 | $10,662.41 |

Version 2 achieved the lowest test MAE among these five models on the 2017 test period.

## 12. Model Improvement and Evaluation

A systematic comparison of six candidate approaches was performed:

| Model | Description |
|---|---|
| M0 | Version 2 Linear Regression |
| M1 | Ridge Regression |
| M2 | Linear Regression with rolling 3-month sales |
| M3 | Linear Regression with 12-month lag |
| M4 | Log-target Linear Regression |
| M5 | Random Forest Regressor |

Models were evaluated using monthly rolling-origin validation. Each validation fold used only historical observations available before the forecast month.

A minimum of 24 training observations per Region-Category series was required.

### Model Selection

Version 2 Linear Regression was retained as the final model.

Ridge Regression with alpha = 1 showed a small improvement over the baseline but did not satisfy the predefined 3% improvement requirement.

### Final Model Evaluation

| Metric | Series-Level | Total-Level |
|---|---:|---:|
| MAE | 2,301.76 | 10,840.91 |
| RMSE | 3,488.97 | 13,838.20 |
| R² | 0.2971 | 0.7117 |
| WAPE | 45.21% | 17.74% |
| Bias | -8.28% | -8.28% |

**Annual sales comparison**

| Metric | Value |
|---|---:|
| Actual sales | $733,215.26 |
| Predicted sales | $672,535.05 |
| Prediction error | -$60,680.20 |
| Percentage error | -8.28% |

The results indicate stronger forecasting performance at the aggregate sales level than at the individual Region-Category level.

### Model Limitations

- Individual Region-Category forecasts have higher percentage errors than aggregate forecasts.
- The model showed an overall underprediction bias of approximately 8.28% in the 2017 evaluation.
- Linear Regression may not capture complex nonlinear relationships or sudden changes in sales patterns.
- Forecasts depend on the historical features available to the model.

## 13. Explainable AI Using SHAP

An explainability module was implemented to understand how the selected Linear Regression model generates sales forecasts.

### Key Features

- SHAP-based global feature importance.
- Grouped feature contributions across Month, Region, Category, Time Trend, and Previous Month Sales.
- Local explanations for individual predictions.
- SHAP dependence plots.
- Reusable Python explanation functions.

### Explainability Results

Global SHAP analysis identified:

1. Month as the most influential feature group.
2. Region as the second most influential feature group.
3. Time Trend, Previous Month Sales, and Category as additional contributors.

SHAP additivity was verified, with a maximum prediction difference of approximately `3.64e-12`.

### Implementation

- `src/explain.py`: reusable SHAP explanation functions.
- `tests/test_explain.py`: explainability unit tests.
- `reports/explainability.md`: detailed explainability report.
- `reports/figures/`: generated SHAP visualisations.

### Limitations

- SHAP explanations describe model behaviour, not causal relationships.
- Correlated features can affect how contributions are distributed.
- Forecasts are limited by the features available to the model.

## 14. Business Decision-Support Application

The project includes an interactive Streamlit application designed to help business managers explore retail performance and review rule-based recommendations.

### Business Overview

- Total sales, total profit, profit margin, and loss-rate KPIs.
- Monthly sales trend.
- Sales and profit by category.
- Regional performance.
- Sub-category profitability visualisation.
- Interactive Year, Region, and Category filters.
- Filtered dataset inspection.

### Recommendations

- Rule-based business recommendations.
- Recommendation severity classification.
- Filtering by rule ID, severity, and entity type.
- Evidence and suggested management actions.

### Business Rules

| Rule | Description |
|---|---|
| R1 | Loss-making sub-categories with significant sales |
| R2 | Discount bands with high loss rates |
| R3 | States with negative margins and significant sales |
| R4 | High-revenue sub-categories with low positive margins |
| R5 | Significant forecast changes requiring review |

The current dataset produces 12 recommendations across R1–R4. R5 is not triggered by the current forecast.

### Application Architecture

- `app/app.py`: Streamlit application and navigation.
- `app/ui.py`: reusable interface components.
- `app/charts.py`: dashboard chart components.
- `src/data.py`: cached dataset loading.
- `src/metrics.py`: business metrics.
- `src/rules.py`: business rule implementation.
- `src/recommendations.py`: recommendation generation.
- `src/visualise.py`: reusable Matplotlib visualisations.

The Prediction and Explainable AI pages are present in the application navigation, but their full interactive integrations remain under development.

## 15. Testing and Verification

The project uses Pytest for automated testing.

The current test suite contains **32 tests** covering:

- Business rule triggers and non-triggers.
- Dashboard behaviour and KPI validation.
- Forecast evaluation metrics.
- SHAP explanation functions.
- Empty and invalid input handling.
- Dynamic forecast-month handling.

Run the full suite:

```powershell
python -m pytest
```

Expected latest local result: **32 passed**.

The test configuration is maintained in `pytest.ini`.

## 16. Repository Structure

```text
xai-business-decision-platform/
│
├── app/
│   ├── app.py
│   ├── charts.py
│   └── ui.py
│
├── data/
│   ├── raw/
│   │   └── Sample - Superstore.csv
│   └── clean/
│       └── superstore_clean.csv
│
├── models/
│   ├── sales_model.joblib
│   └── features.json
│
├── notebooks/
│   ├── day3_indeanalysis.ipynb
│   ├── day4_cleaning.ipynb
│   ├── day12_ml_baseline.ipynb
│   └── day13_model_evaluation.ipynb
│
├── reports/
│   ├── architecture.png
│   ├── data_cleaning_report.md
│   ├── model_evaluation.md
│   ├── explainability.md
│   ├── rules_design.md
│   └── figures/
│
├── src/
│   ├── clean.py
│   ├── data.py
│   ├── discount_bands.py
│   ├── evaluate.py
│   ├── explain.py
│   ├── features.py
│   ├── load_to_mysql.py
│   ├── metrics.py
│   ├── recommendations.py
│   ├── rules.py
│   ├── train.py
│   └── visualise.py
│
├── sql/
├── tests/
│   ├── test_dashboard.py
│   ├── test_evaluate.py
│   ├── test_explain.py
│   └── test_rules.py
│
├── journal.md
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

The data files and generated model artifacts may be excluded from Git depending on the repository's `.gitignore` configuration. This structure is representative; check the repository for the latest file inventory.

## 17. Installation and Setup

### Prerequisites

- Python 3.11 or later
- MySQL Server
- MySQL Workbench
- Git
- VS Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/akilanramesh06-afk/xai-business-decision-platform.git
cd xai-business-decision-platform
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Configure MySQL

Create the database:

```sql
CREATE DATABASE superstore_db;
```

Configure database credentials in a local `.env` file according to the connection settings in the Python loader.

Do not commit `.env` files or database passwords to GitHub.

### Step 5: Prepare the Dataset

Place the original dataset inside:

```text
data/raw/Sample - Superstore.csv
```

Run the cleaning script:

```powershell
python src/clean.py
```

The cleaned dataset is saved at:

```text
data/clean/superstore_clean.csv
```

### Step 6: Load the Dataset into MySQL

```powershell
python src/load_to_mysql.py
```

### Step 7: Run the Streamlit Application

Ensure the cleaned dataset and required model artifacts are available.

```powershell
python -m streamlit run app/app.py
```

Streamlit will provide a local URL for opening the dashboard.

### Step 8: Run Automated Tests

```powershell
python -m pytest
```

## 18. Development Roadmap

| Stage | Work | Status |
|---|---|---|
| 1 | Project definition and architecture | Completed |
| 2 | Python fundamentals and data exploration | Completed |
| 3 | Exploratory data analysis | Completed |
| 4 | Data cleaning and validation | Completed |
| 5 | MySQL integration | Completed |
| 6 | Database normalisation and analytical SQL | Completed |
| 7 | Python–MySQL integration and analytical datasets | Completed |
| 8 | Advanced analysis and feature engineering | Completed |
| 9 | Machine learning and sales forecasting | Completed |
| 10 | Explainable AI using SHAP | Completed |
| 11 | Power BI dashboard development | Completed |
| 12 | Business decision-support application | In Progress |
| 13 | Testing, documentation, and deployment | In Progress |

## 19. Future Enhancements

- Complete interactive forecasting integration in Streamlit.
- Complete interactive SHAP explanations in Streamlit.
- Add more advanced forecasting models.
- Improve time-series validation.
- Add model and data quality monitoring.
- Integrate forecasting outputs into Power BI.
- Improve deployment and application documentation.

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
- Automated testing.
- Git and GitHub project management.

## 21. Author

**Akilan Ramesh*
Computer Science and Business Systems
SRM University
GitHub: [akilanramesh06-afk](https://github.com/akilanramesh06-afk)
---
**Project:** XAI Business Decision Platform
**Focus:** Data Analytics | Business Intelligence | Machine Learning | Explainable AI
## Forecasting Pipeline

The project includes a shared forecasting pipeline implemented in `src/forecast.py`.

The pipeline provides:
- Model artifact loading and feature validation.
- Consistent feature construction during inference.
- Monthly sales forecasting for 12 Region × Category combinations.
- Non-negative forecast outputs.
- Aggregation of individual series forecasts into total sales.
- Reusable forecasting logic across the Prediction and Recommendation modules.

The forecasting pipeline uses a Linear Regression model with time trend, previous-month sales, Region, Category and Month features.

## Forecast Error Analysis

Historical forecast errors are analysed using rolling-origin validation.

The error-profile generation process is implemented in:

`src/build_error_profile.py`

The generated residual distributions are saved in:

`models/error_profile.json`

Historical residual percentiles are used to calculate indicative forecast ranges. These ranges represent historical error behaviour and should not be interpreted as guaranteed prediction intervals.

## Explainable AI

The project integrates SHAP (SHapley Additive exPlanations) to improve model interpretability.

The Explainable AI module provides:

- Local explanations for individual Region × Category forecasts.
- SHAP contribution values for individual model features.
- Grouped global feature importance.
- Human-readable explanations of forecast contributions.
- SHAP additivity validation.

The grouped feature analysis considers:
- Region
- Category
- Month
- Time Trend
- Previous Month Sales

## Testing and Validation

Automated tests are implemented using `pytest`.

The test suite covers:

- Business KPI calculations.
- Business recommendation rules.
- Forecast generation and aggregation.
- Forecast consistency between application modules.
- Day 14 rolling-origin prediction parity.
- SHAP additivity.
- Dashboard rendering and functionality.

Run the complete test suite from the project root:

```bash
python -m pytest -v
```

Latest validation result: **42 tests passed**.

## Data Loading and Caching

Data-loading logic is separated from the Streamlit application.

- `src/data.py` handles data loading.
- `app/app.py` handles Streamlit-level caching using `st.cache_data`.

This separation keeps the source modules independent of the dashboard framework and makes them easier to test.