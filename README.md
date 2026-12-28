# XAI Business Decision Platform

An Explainable AI-powered business decision support platform that analyses retail sales data, identifies profitability drivers, forecasts sales, and helps business managers make informed, data-driven decisions.

## 1. Project Overview

Retail businesses generate large amounts of sales data, but raw transaction records do not automatically provide useful business insights.

This project develops an **Explainable AI Business Decision Support Platform** for regional sales managers at a retail company.

The platform combines:

- Python-based data cleaning and analytics.
- MySQL database design and SQL business analysis.
- Machine learning for monthly sales forecasting.
- Power BI dashboards for business intelligence.
- Explainable AI techniques for interpreting model predictions.
- A planned business-facing decision-support application.

The objective is to move beyond reporting what happened and help managers understand why it happened and what they can investigate next.

## 2. Problem Statement

Business managers often rely on static reports and dashboards that show sales performance but provide limited explanations for changes in profitability.

This project addresses that problem by combining data analytics, relational databases, business intelligence, machine learning, and explainability techniques.

## 3. Project Objectives

1. Clean, preprocess, and validate retail sales data.
2. Design a structured relational database using MySQL.
3. Perform exploratory data analysis and business analysis using Python and SQL.
4. Identify factors associated with low profitability.
5. Develop and evaluate machine learning models for sales forecasting.
6. Apply explainability techniques to interpret model predictions.
7. Build an interactive decision-support interface for business users.

## 4. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualisation | Matplotlib, Seaborn |
| Database | MySQL |
| Database Connectivity | SQLAlchemy, PyMySQL |
| Machine Learning | Scikit-learn |
| Explainable AI | SHAP (planned) |
| Business Intelligence | Power BI |
| Application Interface | Streamlit (planned) |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## 5. Dataset

**Dataset:** Sample Superstore

The project uses the Sample Superstore retail dataset containing historical transaction-level sales information.

### Dataset Information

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
- Product Category and Sub-Category
- Sales
- Quantity
- Discount
- Profit

### Derived Features

The preprocessing stage introduced:

- Year
- Month
- Month Name
- Order Month
- Order Month Date
- Shipping Days
- Is Loss
- Is Extreme Value

## 6. Project Architecture

The project follows a staged data analytics and machine learning architecture.

```text
                   RAW SUPERSTORE DATA
                          |
                          v
                  DATA PREPROCESSING
                   Python + Pandas
                          |
                          v
                DATA CLEANING & VALIDATION
                          |
                          v
                    MYSQL DATABASE
                          |
                          v
                 DATABASE NORMALISATION
                          |
                          v
                  SQL BUSINESS ANALYSIS
                          |
                          v
                PYTHON ANALYTICAL LAYER
                          |
              +-----------+-----------+
              |           |           |
              v           v           v
         DATA ANALYSIS  MACHINE    FEATURE
                       LEARNING  ENGINEERING
                          |
                  +-------+-------+
                  |               |
                  v               v
           SALES FORECASTING  EXPLAINABLE AI
                  |               |
                  +-------+-------+
                          |
                          v
                  BUSINESS DASHBOARD
                          |
                          v
                 DECISION SUPPORT
```

## 7. Repository Structure

The repository is organised into separate directories for data, notebooks, source code, SQL scripts, reports, and tests.

```text
xai-business-decision-platform/
│
├── data/
│   ├── raw/
│   │   └── Sample - Superstore.csv
│   └── clean/
│       └── superstore_clean.csv
│
├── notebooks/
│   ├── day3_indeanalysis.ipynb
│   ├── day4_cleaning.ipynb
│   ├── day12_ml_baseline.ipynb
│   └── day13_model_evaluation.ipynb
│
├── sql/
│   ├── day5_queries.sql
│   └── day6_normalisation_queries.sql
│
├── src/
│   ├── clean.py
│   ├── load_to_mysql.py
│   ├── features.py
│   ├── train.py
│   └── evaluate.py
│
├── tests/
│   └── test_evaluate.py
│
├── reports/
│   ├── architecture.png
│   ├── day1_project_definition.md
│   ├── data_cleaning_report.md
│   ├── ml_problem_definition.md
│   ├── ml_notes.md
│   ├── model_evaluation.md
│   ├── dashboard_notes.md
│   └── figures/
│
├── journal.md
├── requirements.txt
├── README.md
└── .gitignore
```

This is a representative structure. Additional notebooks, reports, and dashboard files are maintained in their respective directories.

## 8. Data Preprocessing and Validation

The original dataset was loaded and processed using Pandas.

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

**Result:** 9,994 records were retained, with zero violations across the implemented validation rules.

### Key Dataset Metrics

| Metric | Value |
|---|---:|
| Total Transactions | 9,994 |
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Loss-Making Transactions | 1,871 |
| Overall Profit Margin | 12.47% |

## 9. MySQL Database Design

The original dataset was imported into MySQL under:

`superstore_db`

The original transaction table is named `sales`.

The database was normalised into four relational tables.

### Normalised Tables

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

**Result:** Normalisation preserved all transaction records and financial totals without join fan-out.

## 10. SQL Business Analysis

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

## 11. Exploratory Data Analysis and Business Insights

The initial analysis produced several findings.

### Regional Performance

- West generated the highest regional sales at $725,457.82.
- Central had the lowest regional profit margin at 7.92%.
- West had a profit margin of 14.94%.

### Customer Segment Performance

- Consumer customers generated the highest total sales.
- Home Office customers had the highest profit margin at 14.03%.

### Product and Sub-Category Performance

- Canon imageCLASS 2200 was the highest-selling product by revenue in the top-products analysis.
- Tables, Bookcases, and Supplies were loss-making sub-categories.
- Furniture had a much lower profit margin than Technology and Office Supplies.
- High sales do not necessarily indicate high profitability.

### Discount Analysis

Higher discount levels were associated with substantially higher loss rates in the dataset.

### Monthly Sales Performance

- The dataset contains 48 months of sales history.
- November 2017 recorded the highest monthly sales at approximately $118,447.82.
- Cumulative sales reached $2,297,200.86 by December 2017.

These are findings from the analysed dataset, not universal conclusions about retail businesses.

## 12. Power BI Business Intelligence Dashboard

An interactive Power BI dashboard was developed using the normalised MySQL database.

### Data Model

The Power BI model includes:

- `dim_customers`
- `dim_products`
- `dim_orders`
- `fact_order_items`
- `Calendar`

Relationships were configured to support analysis across customers, products, orders, and transaction records.

### Dashboard Pages

| Page | Purpose |
|---|---|
| Executive Summary | Overall sales, profit, margin, and business KPIs |
| Sales Performance | Monthly sales trends and year-over-year comparisons |
| Product Analysis | Category and sub-category profitability |
| Regional Analysis | Regional sales and profit comparisons |
| Product Details | Detailed product-level drill-through analysis |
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

## 13. Machine Learning: Monthly Sales Forecasting

A baseline forecasting workflow was developed using the historical Superstore dataset.

### Forecasting Objective

Predict monthly sales across combinations of:

- Region
- Product Category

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

Five forecasting approaches were evaluated:

1. Naive Forecast
2. Seasonal Naive Forecast
3. Series Mean Baseline
4. Linear Regression Version 1
5. Linear Regression Version 2

Version 2 uses one-hot encoding for Region, Category, and Month to represent categorical seasonality.

### 2017 Test Results

| Model | Series-Level MAE | Total-Level MAE |
|---|---:|---:|
| Naive | $3,426.00 | $24,148.23 |
| Seasonal Naive | $2,912.09 | $15,467.89 |
| Series Mean | $2,859.40 | $22,165.90 |
| Version 1 | $2,377.91 | $12,008.06 |
| Version 2 | $2,278.45 | $10,662.41 |

Version 2 achieved the lowest test MAE among the five models on the 2017 test period.

Its total-level WAPE was 17.45%.

## 14. Model Evaluation and Diagnostics

A reusable evaluation module was developed in `src/evaluate.py`.

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| MAE | Average absolute prediction error |
| MSE | Penalises larger prediction errors |
| RMSE | Error measure in the original sales unit |
| R² | Measures explained variation |
| WAPE | Weighted absolute percentage error |
| Bias | Indicates systematic overprediction or underprediction |

### Residual Analysis

Residuals were analysed using:

- Predicted versus actual sales plots.
- Residual distributions.
- Residuals by month.
- Residuals over time.
- Region-Category error comparisons.

The analysis identified substantial forecasting difficulty in several Technology series and large underpredictions in certain region-month combinations.

### Walk-Forward Validation

Historical validation was performed using chronological folds:

| Model | 2015 MAE | 2016 MAE | Average MAE |
|---|---:|---:|---:|
| Naive | $2,645.41 | $3,151.14 | $2,898.27 |
| Seasonal Naive | $2,319.63 | $2,543.36 | $2,431.50 |
| Series Mean | $2,174.75 | $2,423.96 | $2,299.35 |
| Version 1 | $3,157.19 | $2,089.96 | $2,623.57 |
| Version 2 | $4,550.02 | $1,938.01 | $3,244.02 |

The Series Mean baseline achieved the lowest average MAE across the two historical folds.

Version 1 performed better than Version 2 on average across those folds. However, the 2015 regression fold had a rank-deficient feature matrix, an unseen January category, and systematic overprediction.

Version 2 performed better in the 2016 validation period and the 2017 test period.

**Provisional model decision:** Version 2 is retained as the provisional final regression candidate, while Series Mean remains an important benchmark. The 2017 results were used as supporting evidence after investigating the 2015 fold and are not described as an untouched final test.

### Sales Variability Analysis

The coefficient of variation was calculated across all 12 Region-Category series.

The analysis found a positive relationship between sales variability and forecasting error:

- Spearman correlation across all 12 series: 0.77.
- Approximate p-value: 0.003.
- Pearson correlation: 0.86.
- Spearman correlation across eight non-Technology series: 0.55.
- Approximate p-value for non-Technology series: 0.16.

This suggests that higher sales variability is associated with greater forecasting error across the complete set of series. Correlation does not establish causation.

### Testing

A test suite was created in `tests/test_evaluate.py` to verify evaluation metric calculations and error handling.

The tests cover:

- Perfect predictions.
- RMSE and MAE relationship.
- Positive and negative bias.
- Different array lengths.
- Empty arrays.
- NaN values.
- Known numerical metric values.

## 15. Development Progress

| Day | Work Completed |
|---|---|
| Day 1 | Project definition and architecture |
| Day 2 | Python fundamentals |
| Day 3 | Pandas and exploratory analysis |
| Day 4 | Data cleaning and validation |
| Day 5 | MySQL integration |
| Day 6 | Database normalisation and SQL analysis |
| Days 7–10 | Python analytical development and Power BI preparation |
| Day 11 | Power BI dashboard completion and data reconciliation |
| Day 12 | Machine learning baseline forecasting |
| Day 13 | Model evaluation, residual analysis, walk-forward validation, and testing development |

## 16. Installation and Setup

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

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MySQL

Create the database:

```sql
CREATE DATABASE superstore_db;
```

Configure your database credentials using environment variables in a local `.env` file according to the connection settings used by the Python loader.

Do not commit `.env` files or database passwords to GitHub.

### Step 5: Prepare the Dataset

Place the original dataset inside:

```text
data/raw/Sample - Superstore.csv
```

Run the cleaning script:

```bash
python src/clean.py
```

### Step 6: Load the Cleaned Dataset into MySQL

```bash
python src/load_to_mysql.py
```

The cleaned dataset is saved at:

```text
data/clean/superstore_clean.csv
```

### Step 7: Run the Evaluation Tests

From the project root:

```bash
python -m pytest tests/test_evaluate.py -v
```

## 17. Future Enhancements

Planned improvements include:

- Advanced forecasting models and improved time-series validation.
- Hyperparameter tuning and feature selection.
- Explainable AI using SHAP.
- Model interpretation and business-driver analysis.
- Integration of forecasting outputs into Power BI.
- Streamlit-based decision-support application.
- Actionable business recommendations.
- Automated model and data quality monitoring.
- Deployment and documentation improvements.

## 18. Learning Outcomes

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
- Business intelligence and dashboard development.
- Git and GitHub project management.

## 19. Author

**Akilan Ramesh**

Computer Science and Business Systems  
SRM University

GitHub: [akilanramesh06-afk](https://github.com/akilanramesh06-afk)

---

**Project:** XAI Business Decision Platform  
**Focus:** Data Analytics | Business Intelligence | Machine Learning | Explainable AI
## Model Improvement and Deployment

### Model Improvement

The initial sales forecasting model was improved through a systematic comparison of six candidate approaches:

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

Ridge Regression with alpha = 1 showed a small improvement over the baseline, but did not satisfy the predefined 3% improvement requirement. Other candidates did not provide sufficient improvement across the primary and secondary evaluation criteria.

### Final Model Evaluation

The selected model was evaluated on the 2017 period using monthly rolling-origin evaluation.

| Metric | Series-level | Total-level |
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

The results indicate stronger forecasting performance at the aggregate sales level than at the individual Region-Category level. The negative bias indicates that the model underpredicted total sales over the evaluation period.

### Deployment Artifacts

The final model was retrained using all 564 eligible observations after completing the 2017 evaluation.

The following artifacts were saved:

```text
models/
├── sales_model.joblib
└── features.json
```

- `sales_model.joblib`: Trained Linear Regression model.
- `features.json`: Ordered list of the 18 model input features.

Predictions are clipped at zero to prevent negative sales forecasts.

### Testing and Verification

The deployment model was verified for:
- Successful model loading.
- Correct feature count.
- Matching feature order.
- Non-negative prediction outputs.

The project test suite was executed using:

```bash
pytest -q
```

**Result: 8 tests passed.**

### Model Limitations

- Individual Region-Category forecasts have higher percentage errors than aggregate forecasts.
- The model shows an overall underprediction bias of approximately 8.28% in the 2017 evaluation.
- Linear Regression may not capture complex nonlinear relationships or sudden changes in sales patterns.
- The forecasting model is based on historical sales, time, region, and category information.

Future improvements may explore additional business variables, nonlinear models, and improved treatment of seasonal demand patterns.
## Day 15 – Explainable AI (SHAP)

Implemented an explainability module to understand how the selected Linear Regression model generates sales forecasts.

### Key Features
- SHAP-based global feature importance analysis.
- Grouped feature contributions across Month, Region, Category, Time Trend, and Previous Month Sales.
- Local explanations for individual sales predictions.
- SHAP dependence plots to analyse feature relationships.
- Comparison of Linear Regression and Random Forest explanations.
- Plain-language prediction explanations using a reusable Python module.

### Explainability Results
The global SHAP analysis identified:
1. Month as the most influential feature group.
2. Region as the second most influential feature group.
3. Time Trend, Previous Month Sales, and Category as additional contributors.

SHAP additivity was verified, with a maximum prediction difference of approximately `3.64e-12`.

### Implementation
- `src/explain.py` – reusable SHAP explanation functions.
- `tests/test_explain.py` – unit tests for the explainability module.
- `reports/explainability.md` – detailed explainability report.
- `reports/figures/` – generated SHAP visualisations.

### Testing
Full project test suite: **11 tests passed**.

### Model Selection
Linear Regression remains the selected model. Alternative models were evaluated, but none met the predefined improvement criteria.

### Limitations
- SHAP explanations describe model behaviour, not causal relationships.
- Correlated features can affect how contributions are distributed.
- Forecasts are limited by the features available to the model.
## 12. Development Roadmap

| Stage | Work | Status |
|---|---|---|
| 1 | Project definition and architecture | Completed |
| 2 | Python fundamentals and data exploration | Completed |
| 3 | Exploratory data analysis | Completed |
| 4 | Data cleaning and validation | Completed |
| 5 | MySQL integration | Completed |
| 6 | Database normalisation and analytical SQL | Completed |
| 7 | Python–MySQL integration and analytical datasets | Completed |
| 8 | Advanced exploratory analysis and feature engineering | Completed |
| 9 | Machine learning and sales forecasting | Completed |
| 10 | Explainable AI using SHAP | Completed |
| 11 | Power BI dashboard development | Completed |
| 12 | Business decision-support application | In Progress |
| 13 | Testing, documentation, and deployment | In Progress |

The business decision-support application currently includes business overview and rule-based recommendations. Prediction and Explainable AI application-page integrations remain future work.
## Business Decision-Support Application

The project includes an interactive Streamlit application designed to help business managers explore retail performance and review rule-based recommendations.

### Application Features

**Business Overview**
- Total sales, total profit, profit margin and loss-rate KPIs.
- Monthly sales trend.
- Sales and profit by category.
- Sales and performance by region.
- Sub-category profitability visualisation.
- Interactive Year, Region and Category filters.
- Filtered dataset inspection.

**Recommendations**
- Rule-based business recommendations.
- Recommendation severity classification.
- Filtering by rule ID, severity and entity type.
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

- `app/app.py`: Streamlit application and page navigation.
- `app/ui.py`: Reusable interface components.
- `app/charts.py`: Dashboard chart components.
- `src/data.py`: Cached dataset loading.
- `src/metrics.py`: Business metrics.
- `src/rules.py`: Business rule implementation.
- `src/recommendations.py`: Recommendation generation.
- `src/visualise.py`: Reusable Matplotlib visualisations.

### Run the Application

From the project root, activate the virtual environment and execute:

```powershell
python -m streamlit run app/app.py
```

Streamlit will provide a local URL for opening the dashboard in a browser.

### Run Automated Tests

Execute the complete test suite:

```powershell
python -m pytest
```

The current test suite contains 31 tests covering dashboard behaviour, KPI validation, forecasting evaluation, SHAP explanations and business rules.

Latest validation: **31 passed**.

The Prediction and Explainable AI pages are included in the navigation but their full interactive integrations remain under development.
### Run the Streamlit Application

Make sure the cleaned dataset is available at:

```text
data/clean/superstore_clean.csv
```

Launch the application:

```powershell
python -m streamlit run app/app.py
```

### Run Tests

```powershell
python -m pytest
```

The project uses `pytest.ini` for test discovery and configuration.
