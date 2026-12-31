# Data Flow Documentation

## 1. Overview

The XAI Business Decision Support Platform follows a data pipeline that transforms raw retail transaction data into validated datasets, analytical insights, machine learning predictions, explainability outputs, and business recommendations.

## 2. End-to-End Data Flow

```text
Raw Superstore Dataset
        |
        v
Data Cleaning and Validation
        |
        v
Cleaned Superstore Dataset
        |
        +--------------------+
        |                    |
        v                    v
   MySQL Database       Python Analytics
        |                    |
        v                    v
 SQL Business Analysis   Metrics and EDA
        |                    |
        v                    v
 Power BI Dashboard     Feature Engineering
                             |
                 +-----------+-----------+
                 |           |           |
                 v           v           v
             Forecasting  Explainable AI  Business Rules
                 |           |           |
                 +-----------+-----------+
                             |
                             v
                    Streamlit Application
                             |
                             v
                  Business Decision Support
```

## 3. Data Sources and Processing

### 3.1 Raw Dataset

- Source: Sample Superstore dataset.
- Format: CSV.
- Contains retail transaction details, including sales, profit, quantity, discount, customer, product, and shipping information.

### 3.2 Data Cleaning and Validation

The cleaning process is implemented in `src/clean.py`.

Key operations include:
- Handling date columns and data types.
- Checking missing and invalid values.
- Validating sales, profit, quantity, discount, and shipping dates.
- Creating derived analytical features.
- Identifying loss-making transactions and extreme values.

**Output:** `data/clean/superstore_clean.csv`

### 3.3 Database and SQL Analysis

The cleaned dataset is loaded into MySQL for structured querying and business analysis.

SQL analysis supports:
- Sales and profit analysis.
- Regional and category comparisons.
- Customer and product analysis.
- Discount and profitability investigation.

Power BI uses the database and analytical outputs to present business performance through dashboards.

## 4. Python Analytics and Machine Learning

Python modules process the cleaned dataset for analytical and predictive tasks.

- **Metrics:** Calculates sales, profit, margins, and grouped business metrics.
- **Feature engineering:** Prepares data for forecasting and machine learning.
- **Forecasting:** Produces future sales estimates.
- **Explainable AI:** Uses SHAP-based explanations to interpret model predictions.
- **Business rules:** Identifies potential business risks and opportunities.
- **Recommendations:** Converts analytical findings into actionable suggestions.

## 5. Streamlit Application

The Streamlit application provides an interactive interface for exploring the analytical outputs.

Main components:

- `app/app.py`: Application entry point and navigation.
- `app/services.py`: Shared data and analytical services.
- `app/views/`: Individual dashboard pages.
- `app/charts.py`: Chart-building functions.
- `app/ui.py`: Reusable interface components.
- `src/insights.py`: Generates data-driven business insights.

The application includes business overview, sales analytics, product analysis, regional analysis, recommendations, prediction, and explainable AI pages.

## 6. Final Output

The pipeline produces two main user-facing outputs:

1. **Power BI:** Business intelligence dashboards for structured reporting and performance analysis.
2. **Streamlit:** Interactive business decision-support interface combining analytics, predictions, explainability, and recommendations.

## 7. Data Integrity

Data validation is performed during preprocessing, while automated tests verify important analytical functions and application behaviour. The cleaned dataset is used as the common analytical source to maintain consistency across the project.