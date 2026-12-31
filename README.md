XAI Business Decision Platform
An Explainable AI-powered business decision support platform that analyses retail sales data, identifies profitability drivers, forecasts sales, and provides actionable business recommendations.
1. Project Overview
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
2. Project Objectives
1. Clean, preprocess, and validate retail sales data.
2. Design a structured relational database using MySQL.
3. Perform exploratory data analysis and SQL business analysis.
4. Identify factors associated with low profitability.
5. Develop and evaluate machine learning models for sales forecasting.
6. Apply explainability techniques to interpret model predictions.
7. Build interactive business intelligence and decision-support interfaces.
8. Generate rule-based recommendations using measurable business conditions.
3. Technology Stack
Area	Technologies
Programming	Python
Data Analysis	Pandas, NumPy
Data Visualisation	Matplotlib, Seaborn, Plotly
Database	MySQL
Database Connectivity	SQLAlchemy, PyMySQL
Machine Learning	Scikit-learn
Explainable AI	SHAP
Business Intelligence	Power BI
Application Interface	Streamlit
Testing	Pytest
Development	VS Code, Jupyter Notebook
Version Control	Git, GitHub
4. Dataset
Dataset: Sample Superstore

The project uses historical retail transaction-level sales data.
Attribute	Value
Original records	9,994
Original columns	21
Cleaned columns	29
Date range	January 2014 – December 2017
Missing values	0
Important Features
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

### Product Count: Different Counting Methods

The project uses two valid product-counting methods:

- **1,862 unique Product IDs:** Used in the Streamlit application. Products are grouped by `Product ID`, treating each ID as one product.
- **1,894 unique Product ID–Product Name combinations:** Used in SQL and Power BI analysis. Products are counted using the combination of `Product ID` and `Product Name`.

The difference occurs because some Product IDs are associated with multiple product names in the source dataset. These counts represent different grouping definitions rather than a data inconsistency.

When comparing product counts across Python, SQL, and Power BI, the grouping method should always be considered.

## 5. Project Architecture
5. Project Architecture
The project follows a staged data analytics and machine learning architecture.

                 Raw Superstore Dataset
                          |
                          v
                 Data Cleaning (Pandas)
                          |
                          v
                 Data Validation
                          |
                          v
                 Cleaned Superstore Dataset
                          |
              +-----------+-----------+
              |                       |
              v                       v
       MySQL Database          Python Analytics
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
                                      Business Decision
                                           Support
                                                |
                                    +-----------+-----------+
                                    |                       |
                                    v                       v
                              Power BI                Streamlit
                              Dashboard               Application
                                                            |
                                               +------------+------------+
                                               |                         |
                                               v                         v
                                         Business KPIs              Forecasts
                                               |                         |
                                               +------------+------------+
                                                            |
                                                            v
                                                  Rule-Based Recommendations

For a detailed explanation of the end-to-end data pipeline, see [Data Flow Documentation](reports/data_flow.md).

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

The Power BI data model contains five primary tables and one dedicated measures table:

- `fact_order_items`: Stores sales transaction details, including sales, profit, quantity, discount, and product references.
- `dim_orders`: Stores order-level information, including order dates, shipping details, customer references, and geographical attributes.
- `dim_customers`: Stores customer information, including customer name and segment.
- `dim_products`: Stores product information, including product name, category, and sub-category.
- `Calendar`: Provides date attributes for time-based analysis.
- `_Measures`: Dedicated table for organising DAX measures.

### Table Relationships

The model uses one-to-many relationships:

- `dim_customers` → `dim_orders`
- `dim_orders` → `fact_order_items`
- `dim_products` → `fact_order_items`
- `Calendar` → `dim_orders`

This structure connects customer and calendar information through the order dimension, while product and order information support transaction-level analysis.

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

The dashboard metrics were reconciled against the original dataset and normalised database.

## 11. Machine Learning: Monthly Sales Forecasting

A monthly sales forecasting workflow was developed to predict sales across 12 Region-Category combinations using historical Superstore transaction data.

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

- Month and time index (`t`)
- Previous-month sales (`prev_month_sales`)
- One-hot encoded Region
- One-hot encoded Category
- One-hot encoded Month
- Seasonal naive forecasting baseline

Rows without previous-month sales were excluded from model training.

### Models Compared

Five forecasting approaches were evaluated:

1. Naive Forecast
2. Seasonal Naive Forecast
3. Series Mean Baseline
4. Linear Regression Version 1
5. Linear Regression Version 2

Version 2 uses Ordinary Least Squares (OLS) regression with 18 engineered features, including categorical encodings and historical sales information.

### Initial 2017 Test Results

| Model | Series-Level MAE | Total-Level MAE |
|---|---:|---:|
| Naive | $3,426.00 | $24,148.23 |
| Seasonal Naive | $2,912.09 | $15,467.89 |
| Series Mean | $2,859.40 | $22,165.90 |
| Version 1 | $2,377.91 | $12,008.06 |
| Version 2 | $2,278.45 | $10,662.41 |

Version 2 achieved the lowest test MAE among the five evaluated models on the 2017 test period, demonstrating improved forecasting accuracy at both series and aggregate levels.

## 12. Model Improvement and Evaluation

A systematic comparison of six candidate approaches was performed to improve monthly sales forecasting accuracy.

| Model | Description |
|---|---|
| M0 | Version 2 Linear Regression |
| M1 | Ridge Regression |
| M2 | Linear Regression with rolling 3-month sales |
| M3 | Linear Regression with 12-month lag |
| M4 | Log-target Linear Regression |
| M5 | Random Forest Regressor |

Models were evaluated using monthly rolling-origin validation. Each validation fold used only historical observations available before the forecast month, preventing future data leakage.

A minimum of 24 training observations per Region-Category series was required.

### Model Selection

Version 2 Linear Regression was retained as the final model.

Ridge Regression with alpha = 1 showed a small improvement over the baseline but did not satisfy the predefined 3% improvement requirement.

### Final Model Evaluation

The following results were obtained using monthly rolling-origin validation across the 2017 evaluation period.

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
- The model showed an overall underprediction bias of approximately 8.28% during the 2017 evaluation.
- Linear Regression may not capture complex nonlinear relationships or sudden changes in sales patterns.
- Forecasts depend on the historical features available to the model.
- Historical validation performance does not guarantee future forecasting accuracy.
## 13. Explainable AI Using SHAP

The project integrates SHAP (SHapley Additive exPlanations) to explain how the selected Linear Regression model generates monthly sales forecasts.

### Key Features

- SHAP-based global feature importance.
- Grouped feature contributions across Month, Region, Category, Time Trend, and Previous Month Sales.
- Local explanations for individual predictions.
- SHAP dependence plots.
- Reusable explanation functions in a dedicated Python module.
- Cached SHAP explainer and background data to improve application performance.
- Interactive explainability analysis through the Streamlit application.

### Explainability Results

Global SHAP analysis identified:

1. Month as the most influential feature group.
2. Region as the second most influential feature group.
3. Time Trend, Previous Month Sales, and Category as additional contributors.

SHAP additivity was verified, with a maximum prediction difference of approximately `3.64e-12`, indicating that the SHAP contributions reconstruct the model predictions with negligible numerical error.

### Implementation

- `src/explainability.py`: reusable SHAP explanation and importance functions.
- `src/explain.py`: additional explainability implementation.
- `tests/test_explain.py`: explainability tests.
- `reports/explainability.md`: detailed explainability report.
- `reports/figures/`: generated SHAP visualisations.
- `notebooks/day15_explainability.ipynb`: explainability experiments.
- `app/app.py`: integration of SHAP explanations into the Streamlit application.

### Limitations

- SHAP explanations describe model behaviour, not causal relationships.
- Correlated features can affect how contributions are distributed.
- Forecast explanations are limited by the features available to the model.

## 14. Business Decision-Support Application

The project includes an interactive Streamlit application designed to help business managers explore retail performance, analyse profitability, review sales forecasts, understand model predictions, and evaluate rule-based recommendations.

### Application Pages

The application contains eight integrated pages:

| Page | Features |
|---|---|
| Home | Executive summary, business KPIs, dynamically generated insights, dataset scope, methodology, limitations, and navigation guide |
| Business Overview | Sales, profit, profit margin, loss rate, monthly trends, category and regional performance, and filtered dataset inspection |
| Sales Analytics | Monthly sales and profit trends, month-year heatmap, annual performance, year-over-year growth, segment and shipping-mode analysis, and filtered monthly CSV export |
| Product Analysis | Subcategory profitability, top and bottom products by profit, discount-band loss rates, subcategory-discount heatmap, product search, and product-level comparisons |
| Regional Analysis | Region-category profitability heatmap, state-level margins, discount comparisons between profitable and loss-making states, and regional findings |
| Recommendations | Rule-based business recommendations, severity classification, supporting evidence, and suggested management actions |
| Prediction | Monthly sales forecasting, region and category selection, historical forecast error analysis, and what-if exploration |
| Explainable AI | Global feature importance, local SHAP explanations, grouped feature contributions, and model interpretation |

### Global Dashboard Filters

The application provides shared sidebar filters for Year, Region, and Category.

These filters apply to Business Overview, Sales Analytics, Product Analysis, and Regional Analysis.

Home, Recommendations, Prediction, and Explainable AI use the complete historical dataset where appropriate. These pages display notices explaining their filter behaviour. Prediction and Explainable AI also provide their own selectors for exploring regional and category-level results.

### Business Rules

| Rule | Description |
|---|---|
| R1 | Loss-making sub-categories with significant sales |
| R2 | Discount bands with high loss rates |
| R3 | States with negative margins and significant sales |
| R4 | High-revenue sub-categories with low positive margins |
| R5 | Significant forecast changes requiring review |

The current dataset produces 12 recommendations across R1–R4. R5 is not triggered by the current forecast.

### Forecasting and Explainability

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
- Interpretation of the factors influencing predictions.

SHAP explanations describe model behaviour, not causal relationships. Historical residual ranges are empirical estimates, not guaranteed prediction intervals.

### Application Screenshots

Screenshots are stored in `reports/figures/`.

#### Home
![Home dashboard](reports/figures/app_home.png)

#### Business Overview
![Business Overview dashboard](reports/figures/app_business_overview.png)

#### Sales Analytics
![Sales Analytics dashboard](reports/figures/app_sales_analytics.png)

#### Product Analysis
![Product Analysis dashboard](reports/figures/app_product_analysis.png)

#### Regional Analysis
![Regional Analysis dashboard](reports/figures/app_regional_analysis.png)

#### Recommendations
![Recommendations dashboard](reports/figures/app_recommendations.png)

#### Prediction
![Prediction dashboard](reports/figures/app_prediction.png)

#### Explainable AI
![Explainable AI dashboard](reports/figures/app_explainable_ai.png)

### Application Architecture

The Streamlit application follows a modular architecture that separates navigation, reusable services, page implementations, and visualisation components.

| File | Responsibility |
|---|---|
| `app/app.py` | Main application entry point, navigation, and page integration |
| `app/services.py` | Data loading, caching, recommendation generation, SHAP services, and global filtering |
| `app/ui.py` | Reusable interface components and KPI formatting |
| `app/charts.py` | Reusable dashboard chart components |
| `app/views/home.py` | Executive summary and business insights |
| `app/views/overview.py` | Business Overview page |
| `app/views/sales_analytics.py` | Monthly and annual sales analysis |
| `app/views/product_analysis.py` | Product profitability and discount analysis |
| `app/views/regional_analysis.py` | Regional and state-level analysis |
| `app/views/recommendations.py` | Rule-based recommendation interface |
| `app/views/prediction.py` | Sales forecasting interface |
| `app/views/explainability.py` | SHAP explainability interface |

The modular structure improves maintainability, testability, and separation of responsibilities.

## 15. Testing and Verification

The project uses Pytest for automated testing and verification.

The latest full test suite contains **62 passing tests**.

### Test Coverage

- Dashboard rendering and navigation.
- Business KPI calculations and baseline validation.
- Sales, product, and regional analytics.
- Global dashboard filter behaviour.
- Product-level profitability calculations.
- Discount-band and loss-rate calculations.
- Forecast generation and evaluation.
- SHAP explanation functionality and additivity.
- Business recommendation rule triggers and non-triggers.
- Empty and invalid input handling.
- Forecast consistency and historical validation.

### Test Organisation

| Test File | Coverage |
|---|---|
| `tests/test_dashboard.py` | Dashboard rendering, navigation, filters, and KPIs |
| `tests/test_analytics.py` | Sales, product, and regional analytics |
| `tests/test_metrics.py` | Business metrics and baseline validation |
| `tests/test_forecast.py` | Forecasting functionality and rolling-origin validation |
| `tests/test_evaluate.py` | Forecast evaluation metrics |
| `tests/test_rules.py` | Business recommendation rule validation |
| `tests/test_explain.py` | SHAP explanation functionality |

### Automated Test Results

| Result | Count |
|---|---:|
| Tests collected | 62 |
| Passed | 62 |
| Failed | 0 |
| Skipped | 0 |

Execution time: approximately 16.48 seconds.

### Running Tests

Run the complete test suite from the project root:

```powershell
python -m pytest -v -p no:unraisableexception
Python Syntax Validation
Validate the application, source modules, and tests:
python -m compileall -q app src tests
The latest full test execution completed successfully with all 62 tests passing.
16. Repository Structure
xai-business-decision-platform/
│
├── .streamlit/
│   └── config.toml
│
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── app_backup_day17.py
│   ├── charts.py
│   ├── ui.py
│   ├── services.py
│   └── views/
│       ├── __init__.py
│       ├── home.py
│       ├── overview.py
│       ├── sales_analytics.py
│       ├── product_analysis.py
│       ├── regional_analysis.py
│       ├── recommendations.py
│       ├── prediction.py
│       └── explainability.py
│
├── data/
│   ├── raw/
│   └── clean/
│
├── models/
│   ├── error_profile.json
│   ├── features.json
│   └── sales_model.joblib
│
├── notebooks/
│
├── powerbi/
│   └── Superstore_Business_Model.pbix
│
├── reports/
│   └── figures/
│       ├── app_home.png
│       ├── app_business_overview.png
│       ├── app_sales_analytics.png
│       ├── app_product_analysis.png
│       ├── app_regional_analysis.png
│       ├── app_recommendations.png
│       ├── app_prediction.png
│       └── app_explainable_ai.png
│
├── sql/
│
├── src/
│   ├── __init__.py
│   ├── build_error_profile.py
│   ├── clean.py
│   ├── data.py
│   ├── discount_bands.py
│   ├── evaluate.py
│   ├── explain.py
│   ├── explainability.py
│   ├── features.py
│   ├── forecast.py
│   ├── load_to_mysql.py
│   ├── metrics.py
│   ├── recommendations.py
│   ├── rules.py
│   ├── train.py
│   ├── validate.py
│   └── visualise.py
│
├── tests/
│   ├── test_analytics.py
│   ├── test_dashboard.py
│   ├── test_evaluate.py
│   ├── test_explain.py
│   ├── test_forecast.py
│   ├── test_metrics.py
│   └── test_rules.py
│
├── .env.example
├── .gitignore
├── journal.md
├── pytest.ini
├── requirements.txt
├── test_environment.py
└── README.md
Note: Raw and cleaned datasets are excluded from Git using .gitignore. The local .env file containing database credentials must remain private. Model artifacts are tracked separately in the repository.
17. Installation and Setup
Prerequisites
- Python 3.11 or later
- Git
- VS Code (recommended)
- MySQL Server and MySQL Workbench (for database integration)
Step 1: Clone the Repository
git clone https://github.com/akilanramesh06-afk/xai-business-decision-platform.git
cd xai-business-decision-platform
Step 2: Create and Activate a Virtual Environment
python -m venv venv
.\venv\Scripts\Activate.ps1
Step 3: Install Dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Step 4: Configure Environment Variables
Create a local .env file by copying the example configuration:
Copy-Item .env.example .env
Update the database settings in .env:
DB_HOST=localhost
DB_PORT=3306
DB_NAME=superstore_db
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
Keep the actual .env file private. Never commit database credentials to GitHub.
Step 5: Prepare the Dataset
The raw and cleaned datasets are excluded from GitHub. Obtain the original Sample Superstore CSV dataset and place it at:
data/raw/Sample - Superstore.csv
Run the cleaning script:
python src/clean.py
The cleaned dataset will be generated at:
data/clean/superstore_clean.csv
Step 6: Run the Streamlit Application
Ensure that the cleaned dataset and tracked model artifacts are available.
python -m streamlit run app/app.py
Open the local URL displayed by Streamlit to access the dashboard.
Step 7: Configure MySQL Integration (Optional)
Create the database in MySQL:
CREATE DATABASE superstore_db;
After configuring the .env file and generating the cleaned dataset, load the data into MySQL:
python src/load_to_mysql.py
Step 8: Run Automated Tests
Run the complete test suite:
python -m pytest -v -p no:unraisableexception
Dataset-dependent tests are automatically skipped when the cleaned dataset is unavailable.

The latest verified local test result is 62 passed.
18. Development Roadmap
Stage	Work	Status
1	Project definition and architecture	Completed
2	Python fundamentals and data analysis	Completed
3	Data cleaning and validation	Completed
4	MySQL database design and integration	Completed
5	Exploratory data analysis and visualisation	Completed
6	Database normalisation and analytical SQL	Completed
7	Python–MySQL integration and analytical datasets	Completed
8	Advanced analysis and feature engineering	Completed
9	Machine learning and sales forecasting	Completed
10	Model improvement and rolling-origin evaluation	Completed
11	Explainable AI using SHAP	Completed
12	Power BI dashboard development	Completed
13	Streamlit business decision-support application	Completed
14	Automated testing and documentation	Completed
15	Day 18 modular application restructure, analytics pages, filter consistency, UX polish, and final validation	Completed
19. Future Enhancements
- Explore advanced forecasting algorithms and compare their performance with Linear Regression.
- Improve forecasting accuracy for individual Region–Category combinations.
- Add automated model retraining and performance monitoring.
- Introduce data quality monitoring and validation pipelines.
- Integrate forecasting outputs into Power BI.
- Improve application deployment and production infrastructure.
- Explore additional explainability techniques alongside SHAP.
20. Learning Outcomes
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
21. Author
Akilan Ramesh
Computer Science and Business Systems
SRM University
GitHub: akilanramesh06-afk
Project: XAI Business Decision Platform
Focus: Data Analytics | Business Intelligence | Machine Learning | Explainable AI