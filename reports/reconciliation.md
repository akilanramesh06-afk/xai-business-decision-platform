# Cross-Tool Data Reconciliation Report

## 1. Objective

The objective of this report is to document the consistency of the Superstore dataset and its business metrics across the Python analysis pipeline, MySQL database and Power BI dashboard.

The report distinguishes independently verified results from checks that still require execution in external tools.

## 2. Source Dataset

| Metric | Expected value |
|---|---:|
| Total records | 9,994 |
| Total columns after cleaning | 29 |
| Earliest order date | 2014-01-03 |
| Latest order date | 2017-12-30 |
| Total sales | $2,297,200.86 |
| Total profit | $286,397.02 |
| Total quantity | 37,873 |
| Distinct orders | 5,009 |
| Loss-making records | 1,871 |

The cleaned dataset is stored at:

`data/clean/superstore_clean.csv`

The original source dataset is:

`data/raw/Sample - Superstore.csv`

## 3. Python Reconciliation

Python is the primary analysis environment and provides the current independently verified reference values.

The raw CSV reconciliation test reads the original dataset independently using Python's built-in CSV module.

| Validation | Expected result | Status |
|---|---:|---|
| Total rows | 9,994 | Passed |
| Total sales | $2,297,200.86 | Passed |
| Total profit | $286,397.02 | Passed |
| Total quantity | 37,873 | Passed |
| Loss-making records | 1,871 | Passed |
| Distinct orders | 5,009 | Passed |
| Regional sales totals | Four regions match expected values | Passed |

The independent reconciliation test is located in:

`tests/test_raw_reconciliation.py`

The data-quality test suite also verifies dataset dimensions, missing values, dates, postal codes, discount bands and text encoding.

## 4. Regional Sales Reconciliation

The independently calculated regional sales totals are:

| Region | Expected sales |
|---|---:|
| South | $391,721.91 |
| West | $725,457.82 |
| Central | $501,239.89 |
| East | $678,781.24 |
| **Total** | **$2,297,200.86** |

The sum of the four regional totals agrees with overall sales.

## 5. Category Profit Reconciliation

| Category | Total profit | Profit margin |
|---|---:|---:|
| Furniture | $18,451.27 | 2.49% |
| Office Supplies | $122,490.80 | 17.04% |
| Technology | $145,454.95 | 17.40% |
| **Total** | **$286,397.02** | |

Profit margin is calculated as:

`Total Profit / Total Sales * 100`

The overall category profit values reconcile to the dataset's total profit.

## 6. MySQL Reconciliation

The SQL verification queries are maintained in:

`sql/day5_queries.sql`

The script defines the `sales` table with appropriate numeric, date and text data types.

The following SQL checks are available:

| Check | SQL operation | Expected result |
|---|---|---:|
| Total records | COUNT(*) | 9,994 |
| Total sales | SUM(sales) | $2,297,200.86 |
| Total profit | SUM(profit) | $286,397.02 |
| Distinct orders | COUNT(DISTINCT order_id) | 5,009 |
| Loss records | SUM(is_loss) | 1,871 |
| Invalid postal codes | Postal-code length check | 0 |

### Regional verification

The SQL query groups records by region and calculates total sales and profit.

The results should match the regional values documented in Section 4.

### Verification status

**Pending live database verification.**

The SQL schema and verification queries are present in the repository. Actual MySQL execution results must be recorded before claiming that the database has reconciled successfully.

## 7. Power BI Reconciliation

The Power BI model and dashboard assets are maintained in the project reports directory.

The following measures should be checked after refreshing the model:

- Total Sales
- Total Profit
- Total Orders
- Loss Records
- Sales by Region
- Profit by Category
- Profit Margin by Category

### Verification status

**Pending live Power BI refresh and comparison.**

The displayed figures should match the Python reference values in this report.

## 8. Forecasting Model Reconciliation

The forecasting evaluation is documented in:

`reports/model_evaluation.md`

The selected Version 2 model achieved the following 2017 testing results:

| Metric | Result |
|---|---:|
| Series-level MAE | $2,278.45 |
| Series-level RMSE | $3,505.72 |
| Series-level WAPE | 44.75% |
| Total-level MAE | $10,662.41 |
| Total-level RMSE | $14,185.87 |
| Total-level WAPE | 17.45% |
| Total-level R² | 0.70 |

The total-level forecast results are materially stronger than the individual Region-Category series results.

Consequently, the model is more suitable for exploratory aggregate sales planning than detailed regional or category-level allocation.

The model remains a provisional final regression candidate.

## 9. Reconciliation Summary

| Component | Evidence available | Status |
|---|---|---|
| Raw CSV | Independent Python reconciliation test | Verified |
| Cleaned dataset | Data-quality test suite | Verified |
| Regional sales | Independent Python calculations | Verified |
| Category profit | Python analysis results | Verified |
| Forecast evaluation | Model evaluation report | Verified |
| MySQL | SQL verification scripts available | Pending live verification |
| Power BI | Dashboard/model assets available | Pending live verification |

## 10. Conclusion

The Python data pipeline has independently verified the main dataset totals, regional sales, category profit and data-quality conditions.

The SQL verification queries are available for checking consistency in MySQL. Power BI measures must also be refreshed and compared against the Python reference values.

The project should only claim complete cross-tool reconciliation after the live MySQL and Power BI checks have been performed and their results documented.

This report provides a reproducible reference for completing those remaining checks.