# XAI Business Decision Platform

An Explainable AI-powered business decision support platform that analyses retail sales data, identifies profitability drivers, and helps business managers make informed, data-driven decisions.

## 1. Project Overview

Retail businesses generate large amounts of sales data, but raw transaction records do not automatically provide useful business insights.

This project aims to develop an **Explainable AI Business Decision Support Platform** for regional sales managers at a retail company.

The platform will analyse historical sales data to:

- Evaluate sales and profitability across regions, categories, and customer segments.
- Identify loss-making products and transactions.
- Understand factors affecting business profitability.
- Forecast future monthly sales.
- Explain model predictions using Explainable AI (XAI) techniques.
- Present actionable insights through interactive dashboards.

The goal is to move beyond reporting what happened and help managers understand why it happened and what they can investigate next.

## 2. Problem Statement

Business managers often rely on static reports and dashboards that show sales performance but provide limited explanations for changes in profitability.

This project addresses that problem by combining:

- Data analytics using Python and SQL.
- Relational database design using MySQL.
- Interactive business intelligence using Power BI.
- Machine learning for sales forecasting and business analysis.
- Explainable AI techniques to make model outputs understandable.

## 3. Project Objectives

1. Clean, preprocess, and validate retail sales data.
2. Design a structured relational database for transaction management.
3. Perform exploratory data analysis and business analysis using SQL and Python.
4. Identify factors associated with low profitability.
5. Develop machine learning models for sales forecasting.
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
| Explainable AI | SHAP |
| Dashboard | Power BI |
| Application Interface | Streamlit |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

*Some technologies are planned for later development stages and are not yet implemented.*

## 5. Dataset

**Dataset:** Sample Superstore

The project uses the Sample Superstore retail dataset, which contains historical transaction-level sales information.

### Dataset Information

| Attribute | Value |
|---|---:|
| Original records | 9,994 |
| Original columns | 21 |
| Cleaned columns | 29 |
| Date range | January 2014 – December 2017 |
| Missing values | 0 |

### Important Dataset Features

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

The preprocessing stage introduces additional analytical features:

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
             +------------+------------+
             |            |            |
             v            v            v
        DATA ANALYSIS  MACHINE      FEATURE
                       LEARNING    ENGINEERING
                          |
                 +--------+--------+
                 |                 |
                 v                 v
           SALES FORECASTING   EXPLAINABLE AI
                 |                 |
                 +--------+--------+
                          |
                          v
                 BUSINESS DASHBOARD
                          |
                          v
                DECISION SUPPORT
```

## 7. Repository Structure

```text
xai-business-decision-platform/
│
├── data/
│   ├── raw/
│   │   └── Sample - Superstore.csv
│   │
│   └── clean/
│       └── superstore_clean.csv
│
├── notebooks/
│   ├── day3_indeanalysis.ipynb
│   ├── day4_cleaning.ipynb
│   └── ...
│
├── sql/
│   ├── day5_queries.sql
│   └── day6_normalisation_queries.sql
│
├── src/
│   ├── clean.py
│   └── load_to_mysql.py
│
├── reports/
│   ├── architecture.png
│   ├── day1_project_definition.md
│   └── data_cleaning_report.md
│
├── journal.md
├── requirements.txt
├── README.md
└── .gitignore
```

*The structure above represents the intended project organisation. Keep only filenames that actually exist in your repository.*

## 8. Data Preprocessing and Validation

The raw dataset was loaded and processed using Pandas.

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
| Total Sales | 2,297,200.86 |
| Total Profit | 286,397.02 |
| Loss-Making Transactions | 1,871 |

## 9. MySQL Database Design

The original dataset was imported into MySQL under the database:

`superstore_db`

The original transaction table is named `sales`.

To improve database organisation and reduce unnecessary data duplication, the database was normalised into four relational tables.

### Normalised Tables

| Table | Description |
|---|---|
| customers | Stores customer details and customer segments |
| products | Stores product information and classifications |
| orders | Stores order dates, shipping information, and customer references |
| order_items | Stores transaction-level sales, quantity, discount, and profit |

### Database Relationships

- One customer can have multiple orders.
- One order can contain multiple order items.
- One product can appear in multiple order items.

Foreign key constraints are used to maintain referential integrity.

### Normalisation Validation

The normalised database was reconciled against the original sales table.

| Metric | Original | Normalised |
|---|---:|---:|
| Transaction Records | 9,994 | 9,994 |
| Total Sales | 2,297,200.86 | 2,297,200.86 |
| Total Profit | 286,397.02 | 286,397.02 |

Additional validation:

- Missing product references: 0
- Missing order references: 0
- Joined transaction records: 9,994

**Result:** The normalisation process preserved all transaction records and financial totals without join fan-out.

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

## 11. Initial Business Insights

The initial analysis produced several useful findings.

### Regional Performance

- West generated the highest regional sales at 725,457.82.
- West also generated the highest regional profit.
- Central had the lowest regional profit margin at 7.92%.

### Customer Segment Performance

- Consumer customers generated the highest total sales.
- Home Office customers had the highest profit margin at 14.03%.

### Product and Sub-Category Performance

- Canon imageCLASS 2200 was the highest-selling product by revenue in the top-products analysis.
- Tables, Bookcases, and Supplies were loss-making sub-categories.
- High sales do not necessarily indicate high profitability.

### Monthly Sales Performance

- November 2017 recorded the highest monthly sales at 118,447.83.
- The dataset contains 48 months of sales history.
- Cumulative sales reached 2,297,200.86 by December 2017.

These are findings from the initial dataset analysis, not universal conclusions about retail businesses.

## 12. Development Roadmap

The project is being developed incrementally, with each stage building on the previous one.

| Stage | Planned Work | Status |
|---|---|---|
| 1 | Project definition and architecture | Completed |
| 2 | Python fundamentals and data exploration | Completed |
| 3 | Exploratory data analysis | Completed |
| 4 | Data cleaning and validation | Completed |
| 5 | MySQL integration | Completed |
| 6 | Database normalisation and analytical SQL | Completed |
| 7 | Python–MySQL integration and reusable analytical datasets | Upcoming |
| 8 | Advanced exploratory analysis and feature engineering | Upcoming |
| 9 | Machine learning and sales forecasting | Upcoming |
| 10 | Explainable AI using SHAP | Upcoming |
| 11 | Power BI dashboard development | Upcoming |
| 12 | Business decision-support application | Upcoming |
| 13 | Testing, documentation, and deployment | Upcoming |

## 13. Installation and Setup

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

Create the database in MySQL:

```sql
CREATE DATABASE superstore_db;
```

Configure your database credentials using environment variables in a local `.env` file, according to the connection settings used by the Python loader.

Do not commit `.env` or any database passwords to GitHub.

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

The cleaned dataset should be available at:

```text
data/clean/superstore_clean.csv
```

*Use the SQL scripts in the `sql/` directory to explore and analyse the database.*

## 14. Learning Outcomes

This project is also being used as a practical learning experience in:

- Python programming and data manipulation.
- Data cleaning and validation.
- Relational database design and normalisation.
- SQL joins, subqueries, CTEs, and window functions.
- Python–MySQL integration.
- Exploratory data analysis.
- Machine learning and model evaluation.
- Explainable AI.
- Business intelligence and decision support.
- Git and GitHub project management.

## 15. Future Enhancements

Planned improvements include:

- Automated data processing pipelines.
- Advanced profitability analysis.
- Predictive sales forecasting.
- Model interpretation using SHAP.
- Interactive Power BI dashboards.
- A business-facing application with actionable recommendations.
- Model and data quality monitoring.

## 16. Author

**Akilan Ramesh**

Computer Science and Business Systems

SRM University

GitHub: [akilanramesh06-afk](https://github.com/akilanramesh06-afk)

---

**Project:** XAI Business Decision Platform  
**Focus:** Data Analytics | Business Intelligence | Machine Learning | Explainable AI
