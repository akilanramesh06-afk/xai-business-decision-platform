# XAI Business Decision Platform - Development Journal

This journal records work discussed in the project conversation. Items marked pending still need to be run or confirmed locally. Do not mark planned work as completed until its output has been checked.

## Day 1 - Project foundation and dataset inspection

### What I learned
- Descriptive analytics: what happened?
- Diagnostic analytics: why did it happen?
- Predictive analytics: what might happen?
- Prescriptive analytics: what should we do?
- Business Intelligence (BI) focuses on reporting and monitoring performance. Business Analytics uses analysis to understand patterns, investigate causes, predict outcomes, and support decisions.
- Business questions must be answerable from the available data.

### What I built or inspected
- Created the project folder structure and Python virtual environment.
- Set up the Git repository and installed core Python data-analysis libraries.
- Created and used `notebooks/01_dataset_inspection.ipynb`.
- Loaded `Sample - Superstore.csv` using Pandas with `encoding="cp1252"`.
- Observed 9,994 rows and 21 columns.
- Confirmed the presence of `Order Date`, `Region`, `Product Name`, `Category`, `Sales`, and `Profit`.
- Drafted the project definition and initial architecture.

### Problem statement
This project aims to develop an Explainable AI Business Decision Support Platform for regional sales managers at a retail company. It will analyse historical sales data to identify business performance, explain factors affecting profitability, and forecast future monthly sales. The platform will provide understandable, data-driven insights to support better business decisions.

### Business questions
1. What are the total sales? (Descriptive)
2. What is the total profit? (Descriptive)
3. Which product category generates the highest sales? (Descriptive)
4. Which region generates the highest sales? (Descriptive)
5. What will monthly sales look like in upcoming months? (Predictive, must-have)
6. Which transactions are likely to generate a loss? (Classification, stretch goal)
7. What factors contribute to low or negative profit? (Diagnostic)
8. Which region and category combinations have high sales but low profit and need review? (Prescriptive)

### Dataset limitations and decisions
- The dataset has no inventory or stock columns, so inventory-level and stock-allocation claims are out of scope.
- Monetary values are in US dollars (USD).
- The dataset redistribution licence still needs to be checked before committing raw or derived data.

### Errors encountered
- No blocking setup error was confirmed in the conversation.
- A CSV loading/encoding issue was addressed by loading the Superstore CSV with `encoding="cp1252"`.

### What to revise or verify
- Verify the date range, missing values, duplicate rows, and data types.
- Check the dataset licence.
- Confirm that the architecture and journal files are copied into the local repository and committed.

### Interview questions I can answer
- What is the difference between descriptive, diagnostic, predictive, and prescriptive analytics?
- Why is inventory allocation not supported by this dataset?
- Why is monthly sales forecasting the must-have predictive task, while loss prediction is a stretch classification task?

## Day 2 - Python fundamentals

### Planned exercise
- Rewrite the Task 4 loop from memory.
- Explain the `KeyError` case aloud.

### Status
The independent solution and its output have not been recorded in the conversation. Add the code summary, test result, and any errors after completing the exercise.

### What I learned
_To be completed after the independent exercise._

### Errors encountered
_Record exact messages, or write "None" if no errors occurred._

### What to revise
_To be completed after reviewing the exercise._

### Interview questions I can answer
_To be completed after the exercise._

## Day 3 - NumPy and Pandas

### Notebook corrections discussed
- Define `summary_by` before cells that call it.
- Move the float-formatting cell near the top.
- Use `.head(1)` to display the lowest-margin result after sorting in ascending order.
- Print the Discount `count`, `sum`, and `mean` summary table.
- Restart the kernel and run all cells from top to bottom.
- Rewrite one `groupby` operation from memory.

### Status
Verify the corrections and successful Restart & Run All locally. Record the independent `groupby` exercise after completing it.

### What I learned
_To be completed after verification._

### Errors encountered
_Record exact error messages and fixes._

### What to revise
_To be completed after verification._

### Interview questions I can answer
_To be completed after verification._

## Day 4 - Data cleaning

### Planned validation
- Run `python src/clean.py` from the project root.
- Run the script again from inside `src/` to test path handling.
- Compare the script-generated CSV with the notebook-generated CSV.
- Inspect `pd.crosstab(df["Ship Mode"], df["Shipping_Days"])`.
- Write `reports/data_cleaning_report.md` with issue, count, decision, and reason.
- Document the identical-looking duplicate pair and the decision to keep it, if confirmed by the actual checks.
- Generate pinned dependencies using `python -m pip freeze > requirements.txt` from the activated project virtual environment.
- Verify the dataset licence and decide whether raw and derived CSV files may be committed.
- Answer the cleaning checkpoint questions.

### Expected result to verify
The earlier prediction was a cleaned dataset shape of `(9994, 29)` and zero validation violations. This is not a verified result. Replace it with the actual script output.

### Checkpoint answers
1. **Why flag extreme values instead of deleting them?** Extreme values may be genuine business events, such as unusually large orders or high discounts. Deleting them without investigation can remove important information and distort the analysis. Flag them first, inspect their context, and only remove or correct values when there is a defensible reason.
2. **How does a business-key duplicate check differ from a full-row duplicate check?** A full-row check identifies records where every column matches. A business-key check identifies records sharing fields that should identify a business event, such as an order-line identifier. Two rows can share a business key while differing in other fields, so the checks answer different questions. The chosen business key must be justified by the dataset structure.

### Status
Do not mark Day 4 complete until script outputs, path tests, CSV comparison, report, pinned requirements, licence decision, and journal entry have been verified.

### Errors encountered
_Add exact error messages and fixes._

### What I learned
_Add after completing the checks._

### What to revise
_Add after completing the checks._

### Interview questions I can answer
_Add after completing the checks._

## Ongoing project habits

- Make one meaningful Git commit per day.
- Update this journal daily.
- Record exact errors and fixes.
- Do not commit `.env`, credentials, virtual environments, or unapproved datasets.
- Update the progress tracker only after verifying each task.
## Day 5: MySQL Database Integration

### Objective
Integrate the cleaned Superstore dataset with MySQL and prepare the database for business analysis using SQL.

### Tasks Completed

1. Verified that MySQL Server and MySQL Workbench were installed and configured.
2. Created the database `superstore_db`.
3. Created the `sales` table with 28 columns using appropriate SQL data types.
4. Developed a Python script (`src/load_to_mysql.py`) to import the cleaned dataset into MySQL.
5. Used Pandas, SQLAlchemy, PyMySQL and python-dotenv for database integration.
6. Removed the redundant `Order_Month` column before importing the dataset.
7. Converted column names into snake_case and handled date, postal code and Boolean flag data types.
8. Successfully imported the cleaned Superstore dataset into MySQL.

### Database Verification

| Metric | Verified Result |
|---|---:|
| Total records | 9,994 |
| Total sales | 2,297,200.86 |
| Loss-making records | 1,871 |

The SQL verification results matched the expected Pandas results, confirming that the dataset was imported successfully.

### Technical Concepts Learned

- Creating databases and tables using MySQL.
- SQL data types such as INT, VARCHAR, DATE, DECIMAL and TINYINT.
- Connecting Python to MySQL using SQLAlchemy and PyMySQL.
- Loading environment variables securely using python-dotenv.
- Importing Pandas DataFrames into MySQL using `to_sql()`.
- Verifying imported records using SQL aggregate functions.

### Challenges Faced

- Encountered a CSV encoding error while reading the cleaned dataset.
- Resolved the immediate decoding issue by changing the encoding to `latin1`.
- Encountered a warning about deprecated integer display width and an existing-table message in MySQL. Verified the existing table rather than recreating it.

### Current Status

**Completed:** MySQL database setup, table creation, Python integration and dataset import.

**Next:** Execute SQL business analysis queries to evaluate sales, profitability, regional performance, product performance and discount patterns.

### Key Learning

Successfully connected Python-based data cleaning with a relational database. This establishes the SQL data layer required for the Explainable AI Business Decision Support Platform.

## Day 6 – Database Normalisation and Business SQL Analysis

### Objective
Normalise the Superstore database into relational tables and perform business analysis using advanced SQL queries.

### Tasks completed
- Investigated key dependencies before normalisation.
- Created four tables: `customers`, `products`, `orders`, and `order_items`.
- Populated the tables using the original `sales` table.
- Verified foreign key relationships and record counts.
- Reconciled transaction counts, total sales and total profit.
- Completed eight business analysis queries.

### Validation
- Original transaction rows: 9,994
- Normalised transaction rows: 9,994
- Total sales: 2,297,200.86
- Total profit: 286,397.02
- Missing product references: 0
- Missing order references: 0

### Business insights
- West region generated the highest sales and profit.
- Central region had the lowest regional profit margin.
- Tables, Bookcases and Supplies were loss-making sub-categories.
- Canon imageCLASS 2200 was the highest-profit product in the dataset's top-selling product list.
- November 2017 recorded the highest monthly sales.
- The running total reached 2,297,200.86 by December 2017.

### SQL concepts learned
CTEs, joins, foreign keys, window functions, LAG(), ROW_NUMBER(), PARTITION BY, EXISTS, NOT EXISTS, CASE, and cumulative aggregation.

### Outcome
Successfully normalised the Superstore database without losing transaction records or changing financial totals. Completed eight analytical SQL queries to support business decision-making.
## Day 7 – Exploratory Data Analysis and Business Insights

### Objective
Perform exploratory data analysis (EDA) on the cleaned Superstore dataset to understand sales patterns, profitability, discount behaviour, seasonal trends, regional performance, and the impact of outliers.

### Tasks Completed

1. **Descriptive Statistics**
   - Calculated mean, median, mode, standard deviation, minimum, maximum, IQR, and skewness for Sales, Profit, Discount, and Quantity.
   - Identified significant right-skewness in Sales and Profit distributions.

2. **Distribution Analysis**
   - Created histograms for Sales and Profit.
   - Applied `np.log1p()` to Sales to reduce right-skewness and improve distribution visibility.
   - Examined Profit separately because it contains negative values.

3. **Correlation Analysis**
   - Calculated Pearson and Spearman correlations.
   - Compared linear and rank-based relationships between Discount, Sales, and Profit.

4. **Discount Analysis**
   - Grouped transactions into discount bands.
   - Calculated loss rates for each discount band.
   - Created a sub-category versus discount-band crosstab.
   - Investigated discount and loss relationships within Binders, Tables, Phones, and Paper.

5. **Seasonality and Trend Analysis**
   - Created a Year × Month sales pivot table.
   - Analysed Q4 and September–December sales contributions.
   - Calculated year-over-year growth and three-month rolling averages.
   - Compared annual sales growth, profit growth, and profit margins.

6. **Sales and Profit Concentration**
   - Performed Pareto analysis for products and customers.
   - Investigated the concentration of sales and profit among top contributors.
   - Identified loss-making products and customers.

7. **Regional Analysis**
   - Compared profit margins across regions and product categories.
   - Investigated Central region's low profitability.
   - Compared Central and West discount levels and category sales mix.
   - Identified Illinois and Texas as major contributors to Central's losses.

8. **Outlier Impact Analysis**
   - Compared profitability with and without extreme-value transactions.
   - Examined the effect of removing the top and bottom 1% of Profit values.
   - Evaluated how extreme transactions influence overall profit margins.

9. **Business Findings**
   - Prepared five evidence-based findings covering discount-related losses, sales and profit growth, regional profitability, outlier impact, and transaction distribution.

### Key Results

| Metric | Result |
|---|---:|
| Total transactions | 9,994 |
| Total sales | 2,297,200.86 |
| Total profit | 286,397.02 |
| Overall profit margin | 12.47% |
| Average sales per transaction | 229.86 |
| Median sales per transaction | 54.49 |
| Central region profit margin | 7.92% |
| West region profit margin | 14.94% |
| Highest discount-band loss rate | 100% |
| 2017 sales growth | 20.36% |
| 2017 profit growth | 14.24% |

### Important Business Insights

- Higher discount bands showed a strong association with transaction losses.
- Central region had a significantly lower profit margin than West.
- Sales growth exceeded profit growth in 2017, indicating pressure on profitability.
- Q4 contributed approximately 37–39% of annual sales.
- Extreme-value transactions significantly affected reported profit and profit margin.
- Median Sales provided a more representative measure of a typical transaction than mean Sales.

### Python Concepts Practised

- Pandas grouping, aggregation, pivot tables, and crosstabs.
- NumPy transformations and numerical calculations.
- Matplotlib and Seaborn visualisations.
- Pearson and Spearman correlation.
- Time-series analysis and rolling averages.
- Pareto analysis and outlier detection.
- Business interpretation of statistical results.

### Outcome

Completed all nine Day 7 exploratory data analysis tasks and prepared five evidence-based business findings. Developed a better understanding of the factors influencing retail profitability and identified areas requiring further investigation.

### Next Step

Proceed to the next project stage: connect Python with MySQL, retrieve analytical data using SQL queries, validate Python results against database results, and prepare datasets for Power BI.
## Day 8 – Data Visualisation and Reusable Chart Functions

### Objective
Transform the findings from Day 7 exploratory data analysis into clear, manager-friendly visualisations. Develop reusable chart functions to generate consistent business visualisations and save them for project documentation and future dashboard development.

### Tasks Completed

1. **Project Setup**
   - Created `notebooks/day8_visualisation.ipynb`.
   - Loaded the cleaned Superstore dataset containing 9,994 records and 29 columns.
   - Configured Seaborn and Matplotlib visualisation styles.
   - Established a consistent colour scheme for loss-making and positive results.
   - Created the `reports/figures/` directory.

2. **Discount vs Loss Rate**
   - Created a bar chart showing loss rates across None, Low, Mid, and High discount bands.
   - Created a second chart comparing discount-related losses across Binders, Phones, and Tables.
   - Identified a strong association between higher discount levels and transaction losses.

3. **Sales Seasonality**
   - Created a multi-line chart comparing monthly sales across 2014–2017.
   - Highlighted November and December to communicate seasonal sales patterns.
   - Identified November 2017 as the highest-sales month, with sales of 118,447.82.
   - Observed that Q4 contributes approximately 37–39% of annual sales.

4. **Sub-category Profitability**
   - Created a sorted horizontal bar chart showing profit margins across all 17 sub-categories.
   - Highlighted loss-making sub-categories in red.
   - Identified Tables (-8.56%), Bookcases (-3.02%), and Supplies (-2.55%) as loss-making sub-categories.

5. **Central Region Profitability**
   - Created a horizontal bar chart comparing profit margins across all 13 Central region states.
   - Highlighted Illinois and Texas as major contributors to regional losses.
   - Compared their profit margins and average discount levels.
   - Illinois recorded a -15.73% margin with a 39% average discount, while Texas recorded a -15.12% margin with a 37% average discount.

6. **Product Sales Concentration**
   - Created a Pareto curve showing cumulative sales contribution by product.
   - Identified that 423 products, representing approximately 22.33% of the 1,894 unique products, generate 80% of total sales.
   - Highlighted the concentration of revenue among a relatively small group of products.

7. **Reusable Visualisation Functions**
   - Created `src/visualise.py`.
   - Implemented reusable functions for all five chart topics, including the additional sub-category discount comparison.
   - Tested the functions by importing them into the Day 8 notebook.
   - Successfully regenerated all six chart images through the reusable functions.

### Generated Outputs

Notebook:
- `notebooks/day8_visualisation.ipynb`

Python module:
- `src/visualise.py`

Chart images:
- `reports/figures/chart1_discount_loss_rate.png`
- `reports/figures/chart1b_subcategory_discount_loss.png`
- `reports/figures/chart2_sales_seasonality.png`
- `reports/figures/chart3_subcategory_profitability.png`
- `reports/figures/chart4_central_state_profitability.png`
- `reports/figures/chart5_product_pareto.png`

### Key Business Insights

- Higher discount levels are strongly associated with increased transaction losses.
- Sales activity is stronger towards the end of the year, particularly in November.
- Tables, Bookcases, and Supplies generate negative profit margins.
- Illinois and Texas have significantly negative profit margins within Central region.
- Approximately 22.33% of products generate 80% of total sales.

### Python Concepts and Tools Practised

- Matplotlib figure and axes management.
- Seaborn bar plots and line plots.
- Horizontal bar charts and annotations.
- Pareto analysis and cumulative percentages.
- Pandas aggregation and sorting.
- Reusable Python functions and module imports.
- Python module reloading using `importlib`.
- Saving high-resolution visualisations using `savefig()`.

### Outcome

Successfully transformed the Day 7 analytical findings into six business-oriented chart images. Developed and tested reusable visualisation functions in `src/visualise.py`, making the chart generation process easier to maintain and reuse.

### Next Step

Integrate the generated visualisations into the project documentation and proceed towards Python–MySQL analytical integration and preparation of datasets for Power BI.
## Day 9 – Power BI Integration and Data Modelling

### Objective
Connect the existing MySQL database to Power BI, prepare the normalized tables using Power Query, build relationships between tables, create a Calendar table, and validate Power BI results against the original MySQL analytical results.

### Tasks Completed

#### 1. MySQL Database Connection
- Connected Power BI Desktop to the MySQL database `superstore_db`.
- Used Database authentication with the MySQL credentials.
- Installed/configured the MySQL Connector/NET required for the connection.
- Imported the four normalized tables:
  - `customers`
  - `products`
  - `orders`
  - `order_items`

#### 2. Power Query Data Transformation
Renamed the imported queries:

- `dim_customers`
- `dim_products`
- `dim_orders`
- `fact_order_items`

Performed data preparation:
- Removed unnecessary nested table columns.
- Set appropriate data types for identifiers, dates, quantities, discounts, and financial values.
- Kept Postal Code as Text.
- Set Sales and Profit as Fixed Decimal Number.
- Enabled Column Quality, Column Distribution, and Column Profile.
- Switched profiling to the entire dataset.
- Checked for errors, empty values, and duplicate key values.

#### 3. Data Model and Relationships

Created three primary relationships:

| One-side table | Many-side table | Relationship key |
|---|---|---|
| dim_customers | dim_orders | customer_id |
| dim_orders | fact_order_items | order_id |
| dim_products | fact_order_items | product_key |

All three relationships use:
- One-to-many cardinality.
- Single-direction cross-filtering.
- Active relationships.

#### 4. Calendar Table

Created a calculated Calendar table using DAX and the CALENDAR function.

Added the following columns:
- Date
- Year
- Month_Number
- Month_Name
- Quarter

Additional configuration:
- Marked Calendar as a Date table.
- Sorted Month_Name by Month_Number.
- Created an active one-to-many relationship between Calendar[Date] and dim_orders[order_date].
- Kept order_date as the active date relationship rather than creating a second active relationship for ship_date.

#### 5. Model Organisation

- Hid technical identifier columns from Report view.
- Kept relationship keys available internally for model filtering.
- Set the State geographic data category.
- Reviewed the overall model structure.

The model follows a normalized, snowflake-style structure, with customer and date information connected through the orders table and products connected directly to the transaction fact table.

#### 6. Data Reconciliation Against MySQL

Validated Power BI results against the existing MySQL analytical outputs.

**Overall reconciliation**

| Metric | Power BI Result |
|---|---:|
| Transaction count | 9,994 |
| Total Sales | 2,297,200.86 |
| Total Profit | 286,397.02 |

**Regional Sales**

| Region | Sales |
|---|---:|
| Central | 501,239.89 |
| East | 678,781.24 |
| South | 391,721.91 |
| West | 725,457.82 |

**Sales by Customer Segment**

| Segment | Sales |
|---|---:|
| Consumer | 1,161,401.35 |
| Corporate | 706,146.37 |
| Home Office | 429,653.15 |

**Sales by Year**

| Year | Sales |
|---|---:|
| 2014 | 484,247.50 |
| 2015 | 470,532.51 |
| 2016 | 609,205.60 |
| 2017 | 733,215.26 |

**Category Profit Margins**

| Category | Profit Margin |
|---|---:|
| Furniture | 2.49% |
| Office Supplies | 17.04% |
| Technology | 17.40% |

All six reconciliation checks matched the expected MySQL results.

### Key Concepts Learned

- Connecting Power BI to MySQL.
- Power Query data transformation.
- Column profiling and data quality validation.
- Data types and fixed decimal numbers.
- Primary keys and foreign keys.
- One-to-many relationships.
- Single-direction cross-filtering.
- Date dimension creation using DAX.
- Calendar tables and month sorting.
- Fact and dimension tables.
- Data reconciliation between SQL and Power BI.
- Understanding normalized and snowflake-style schemas.

### Outcome

Successfully integrated the normalized MySQL database with Power BI and established a working five-table analytical model, including the Calendar table. Verified transaction counts, total financial values, regional sales, customer segment sales, yearly sales, and category profitability against the MySQL results.

### Next Step

Proceed to DAX-based analytical measures, including Total Sales, Total Profit, Profit Margin, Total Orders, and Year-over-Year Growth. Use these measures to develop an interactive business performance dashboard in Power BI.
## Day 10 – Power BI Measures and Dashboard Validation

### Objective
Create reusable DAX measures in Power BI, build KPI cards and validate the dashboard against the previously calculated Python and MySQL results.

### Tasks Completed

**1. Created a dedicated Measures table**

Organised DAX measures into folders:
- Sales
- Profit
- Loss
- Regional
- Time

**2. Created DAX measures**

Implemented the following measures:

- Total Sales
- Total Profit
- Total Quantity
- Transactions
- Total Orders
- Average Order Value
- Profit Margin %
- Average Discount
- Loss Transactions
- Loss Rate %
- Total Loss Amount
- Central Sales
- Sales Share %
- Sales YTD
- Sales PY
- YoY Growth %

**3. Built KPI Cards**

Created cards to display:
- Total Transactions
- Total Orders
- Total Sales
- Total Profit
- Profit Margin
- Loss Transactions
- Loss Rate
- Average Order Value
- Average Discount
- Central Sales

**4. Validated Business Metrics**

Compared Power BI results with the previously calculated Python and SQL results.

| Metric | Validated Value |
|---|---:|
| Transactions | 9,994 |
| Total Orders | 5,009 |
| Total Sales | ₹2,297,200.86 |
| Total Profit | ₹286,397.02 |
| Average Order Value | ₹458.61 |
| Loss Transactions | 1,871 |
| Loss Rate | 18.72% |
| Average Discount | 15.6% |
| Central Sales | ₹501,239.89 |
| West Sales Share | 31.58% |
| Overall Profit Margin | 12.47% |

**5. Regional and Category Analysis**

Created a matrix visual showing:
- Sales by region and category.
- Profit by region and category.
- Profit margin by region and category.
- Year-wise regional performance.

Confirmed that Central has the lowest regional profit margin at 7.92%, while West has the highest at 14.94%.

**6. Time Intelligence Measures**

Created and tested:
- Sales YTD
- Sales PY
- YoY Growth %

Validated annual sales growth:
- 2015: -2.83%
- 2016: +29.47%
- 2017: +20.36%

**7. Calendar Table Improvement**

Added a `Year-Month` calculated column to the Calendar table.

Created a `YearMonthSort` numeric column to ensure chronological sorting of monthly labels and hid the helper column from Report View.

### Concepts Learned

- DAX measures and calculated columns.
- CALCULATE and DIVIDE functions.
- DISTINCTCOUNT and AVERAGE.
- Time intelligence functions such as TOTALYTD.
- Previous-year calculations and year-over-year growth.
- Sorting date labels chronologically.
- KPI cards and matrix visuals.
- Cross-validating Power BI results against SQL and Python.

### Outcome

Successfully created and validated the core Power BI business measures and KPI dashboard. The dashboard reconciles with the previously established dataset totals and analytical results.

### Next Steps

- Create a monthly sales trend line chart using Year-Month.
- Analyse monthly sales patterns and seasonality.
- Improve dashboard layout and interactivity.
# Day 11 – Power BI Dashboard Refinement and Validation

## Objective
Validate the Power BI dashboard against the original dataset and improve the visual presentation, readability and accuracy of the business insights.

## Tasks Completed

### 1. Database Encoding Correction
- Identified character encoding corruption in customer and product names.
- Corrected the cleaned CSV export to use UTF-8 with BOM (`utf-8-sig`).
- Configured the SQLAlchemy MySQL connection to use `utf8mb4`.
- Re-imported the corrected records into the MySQL `sales` table.
- Repaired the corrupted product name in the normalized `products` table while preserving the existing product key.
- Verified that special characters such as `ü`, `“` and `”` display correctly in MySQL and Power BI.
- Created backup tables before modifying existing database records.

### 2. Power BI KPI Validation
Compared the Power BI measures against the validated dataset and MySQL results.

| Metric | Validated Value |
|---|---:|
| Transactions | 9,994 |
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Profit Margin | 12.47% |

All four measures matched the expected results.

### 3. Dashboard Visual Refinement
- Started refining the Executive Summary page.
- Changed the Monthly Sales Trend chart interpolation type from Smooth to Linear to avoid unnecessary curve smoothing.
- Planned improvements to KPI card alignment and chart sizing.

## Remaining Tasks
1. Arrange the six main KPI cards in one horizontal row.
2. Widen the Monthly Sales Trend chart and position the Category Profit Margin chart beside it.
3. Convert the YoY Growth chart into a column chart with data labels.
4. Correct profit colour formatting in the Product Analysis page.
5. Enlarge the Discount Band × Subcategory matrix.
6. Sort the Product Details table by Profit in ascending order.
7. Add Average Discount to the Central State Profitability chart tooltip.
8. Correct the Regional Sales chart title.
9. Perform final dashboard testing and export the report.

## Outcome
The database encoding issue was resolved, and the Power BI financial measures were successfully reconciled with the original dataset. Dashboard visual refinement has started, with further improvements remaining.
# Day 12 – Machine Learning Baseline Forecasting

## Objective
Build a monthly sales forecasting baseline using Machine Learning and evaluate Linear Regression against three simpler forecasting methods.

## Tasks Completed

1. Created the monthly sales panel using the Sample Superstore dataset.
2. Aggregated sales by Month, Region and Category.
3. Generated a complete panel containing 576 observations (48 months × 4 regions × 3 categories).
4. Created forecasting features:
   - Month
   - Time trend (`t`)
   - Previous month's sales (`prev_month_sales`)
   - Same month previous year's sales (`seasonal_naive_sales`)
5. Removed 12 rows with missing previous-month sales.
6. Split the dataset chronologically:
   - Training: 420 rows (February 2014 – December 2016)
   - Testing: 144 rows (January – December 2017)
7. Implemented and evaluated three baseline forecasting methods:
   - Naive
   - Seasonal Naive
   - Series Mean
8. Trained a Linear Regression model using scikit-learn.
9. Compared model performance using Mean Absolute Error (MAE).
10. Visualized actual versus predicted monthly sales for 2017.
11. Investigated prediction errors and checked for negative predictions.
12. Created reusable feature-engineering functions in `src/features.py`.

## Model Evaluation Results

| Model | Test MAE |
|---|---:|
| Naive | $3,426.00 |
| Seasonal Naive | $2,912.09 |
| Series Mean | $2,859.40 |
| Linear Regression | **$2,377.91** |

Linear Regression outperformed all three baseline methods, improving MAE by approximately 16.84% compared with the best baseline.

## Key Findings

- Linear Regression captured the general upward sales trend.
- The model struggled with sudden sales increases, particularly in November 2017.
- November had the largest aggregate prediction error of $41,925.67.
- March and September also showed significant prediction errors.
- No negative predictions were produced across the 144 test observations.
- Same-month Profit, Quantity and Discount were excluded to prevent data leakage.

## Challenges and Solutions

- Encountered a `ModuleNotFoundError` while importing the reusable feature module.
- Fixed the issue by adding the project root directory to Python's `sys.path`.
- Encountered a harmless pandas warning when rounding datetime columns. Used formatting for numeric columns instead.

## Files Created

- `notebooks/day12_ml_baseline.ipynb`
- `src/features.py`
- `reports/ml_problem_definition.md`
- `reports/ml_notes.md`
- `reports/figures/day12_forecast_comparison.png`

## What I Learned

- How to prepare time-series data for machine learning.
- How to create lag-based and seasonal forecasting features.
- Why chronological train-test splitting is important.
- How to prevent data leakage.
- How to build baseline forecasting models.
- How to train and evaluate Linear Regression using scikit-learn.
- How to interpret MAE and compare forecasting models.
- How to organize reusable Python functions into separate modules.

## Next Steps

- Experiment with Random Forest and Gradient Boosting.
- Improve forecasting accuracy around seasonal sales peaks.
- Explore additional lag features and rolling averages.
- Compare advanced models against the Linear Regression baseline.
### Additional Experiment: One-Hot Month Encoding

After reviewing the initial Linear Regression model, I identified that numeric Month encoding limited the model's ability to represent seasonal patterns.

I developed Version 2 using one-hot encoding for Region, Category and Month.

Results:

- Version 1 test MAE: $2,377.91
- Version 2 test MAE: $2,278.45
- Series-level improvement: 4.18%
- Version 2 total-level MAE: $10,662.41
- Version 1 total-level MAE: $12,008.06
- Seasonal Naive total-level MAE: $15,467.89

Version 2 outperformed both Version 1 and Seasonal Naive at the total-sales level.

I also calculated training MAE to support future overfitting analysis.

**Learning:** One-hot encoding allows Linear Regression to learn individual monthly effects rather than assuming a straight-line relationship between month number and sales.

**Status:** Additional model-improvement experiment completed.

**Status: Day 12 Completed Successfully.**
## Day 13 – Model Evaluation and Forecasting Diagnostics

### Objective
Evaluate the forecasting models developed on Day 12, compare their performance, analyse prediction errors, and identify a suitable provisional regression model.

### Work Completed
- Implemented reusable evaluation metrics in `src/evaluate.py`, including MAE, MSE, RMSE, R², WAPE, and Bias.
- Compared five forecasting approaches: Naive, Seasonal Naive, Series Mean, Linear Regression Version 1, and Version 2.
- Evaluated model performance on the 2017 test period at both series and total monthly sales levels.
- Created residual analysis visualisations to investigate underprediction, overprediction, and error patterns.
- Analysed forecasting performance across all 12 Region-Category combinations using WAPE.
- Investigated model complexity and possible overfitting by comparing training and test errors.
- Performed walk-forward validation using the 2015 and 2016 chronological folds.
- Investigated the poor 2015 Version 2 performance and identified rank deficiency, perfect correlation between `Month` and `t`, and an unseen January category.
- Analysed the relationship between sales variability and forecasting error using the coefficient of variation.

### Key Findings
- Version 2 achieved the lowest 2017 test MAE of **$2,278.45** at series level.
- Version 2 achieved a total-level MAE of **$10,662.41** and WAPE of **17.45%**.
- The Series Mean baseline achieved the lowest average MAE across the two historical validation folds at **$2,299.35**.
- Version 1 performed better than Version 2 on average across the two historical validation folds.
- Version 2 performed better in the 2016 validation period and the 2017 test period.
- Technology series generally showed high forecasting errors and sales variability.
- Across all 12 series, CV and WAPE had a positive Spearman correlation of **0.77**.

### Model Selection and Limitations
Version 2 was retained as the provisional final regression candidate, while the Series Mean model was kept as a benchmark. The 2017 results were used as supporting evidence after investigating the 2015 fold, so they are not treated as an untouched final test.

The evaluation also highlighted limitations caused by the small historical dataset, irregular monthly sales patterns, and differences in performance across validation periods.

### Testing and Next Steps
- Consolidate duplicated notebook analysis cells.
- Correct the outdated model-selection explanation in the notebook.
- Restart and run all notebook cells to verify reproducibility.
- Run the evaluation module tests using pytest.
- Define a minimum training-history requirement before conducting Day 14 experiments.

### Learning Outcome
Learned how to evaluate forecasting models beyond a single error metric, interpret residual patterns, investigate possible overfitting, perform chronological validation, and distinguish between validation evidence and supporting test-period evidence.
## Day 14 – Model Improvement and Deployment

**Date:** 24 December 2026

### Objectives
- Improve the baseline sales forecasting model.
- Compare different regression and machine learning approaches.
- Evaluate models using rolling-origin validation.
- Select the final forecasting model.
- Save the trained model for future predictions.
- Verify the deployment artifacts and run unit tests.

### Work Completed

**1. Model improvement experiments**

Compared the following candidate models:

- M0: Version 2 Linear Regression (baseline).
- M1: Ridge Regression with different alpha values.
- M2: Linear Regression with a rolling three-month sales feature.
- M3: Linear Regression with a 12-month lag feature.
- M4: Linear Regression using a log-transformed target.
- M5: Random Forest Regressor.

Used monthly rolling-origin validation with a minimum of 24 training observations per Region-Category series.

The 12-month lag model was excluded from the 2016 validation because it did not meet the minimum training-history requirement. Its performance was not treated as a failed result.

**2. Model comparison and selection**

Compared candidates using:
- Primary metric: Mean Absolute Error (MAE).
- Secondary metric: Total-level Weighted Absolute Percentage Error (WAPE).

Ridge Regression with alpha = 1 produced only a small improvement over the baseline. It did not meet the predefined 3% improvement threshold.

Therefore, Version 2 Linear Regression (M0) was retained as the selected model.

**3. Final 2017 rolling-origin evaluation**

Evaluated the selected model on 2017 using monthly refitting.

| Metric | Series-level | Total-level |
|---|---:|---:|
| MAE | 2,301.76 | 10,840.91 |
| RMSE | 3,488.97 | 13,838.20 |
| R² | 0.2971 | 0.7117 |
| WAPE | 45.21% | 17.74% |
| Bias | -8.28% | -8.28% |

Actual annual sales: $733,215.26

Predicted annual sales: $672,535.05

Annual prediction error: -$60,680.20 (-8.28%).

The model performed better at the aggregate sales level than at the individual Region-Category series level. The negative bias indicates an overall tendency to underpredict sales.

**4. Model deployment preparation**

Trained the selected Linear Regression model using all 564 eligible observations after completing the final evaluation.

Saved the deployment artifacts:

- `models/sales_model.joblib`
- `models/features.json`

Verified that:
- The model expects 18 features.
- The saved feature list contains 18 features.
- Feature ordering matches the model input.
- Prediction output is clipped to prevent negative sales forecasts.

**5. Testing**

Executed the project test suite using `pytest -q`.

Result: **8 tests passed**.

### Challenges and Fixes

- Encountered a missing `predict_sales` import because the function was not available in the imported module. Corrected the function and reloaded the module.
- Encountered an undefined `feature_names` variable during deployment verification. Loaded the saved feature names from `models/features.json`.
- Verified feature count and feature ordering before using the deployment model.

### Key Learnings

- Rolling-origin validation provides a more realistic evaluation of time-series forecasting than a random train-test split.
- Additional features and model complexity do not automatically improve forecasting performance.
- Ridge Regression offered only a marginal improvement over the baseline.
- Aggregate forecasting accuracy can differ considerably from individual-series accuracy.
- Model artifacts must preserve the exact feature order used during training.
- Negative predictions need to be handled because sales cannot be negative.

### Final Outcome

Day 14 completed successfully. The Version 2 Linear Regression model was retained as the final model, evaluated using rolling-origin validation, saved for deployment, and verified with all 8 unit tests passing.

### Files Created or Updated

- `notebooks/day14_model_improvement.ipynb`
- `src/train.py`
- `src/validate.py`
- `reports/day14_plan.md`
- `reports/day14_complete_experiment_log.csv`
- `reports/day14_experiment_results.csv`
- `reports/model_improvement.md`
- `models/sales_model.joblib`
- `models/features.json`
## Day 15 – Explainable AI (SHAP)

**Completed:**
- Rebuilt the training feature matrix and aligned all 18 features with the saved model.
- Loaded the trained Linear Regression model and calculated SHAP values.
- Verified SHAP additivity. Maximum difference was approximately `3.64e-12`.
- Analysed global feature importance and grouped contributions by Month, Region, Category, Time Trend, and Previous Month Sales.
- Generated local explanations for three sample predictions.
- Created SHAP dependence plots for previous-month sales and time trend.
- Compared Linear Regression explanations with an exploratory Random Forest model.
- Implemented `src/explain.py` with grouped SHAP contributions and plain-language prediction explanations.
- Added unit tests for the explainability module.

**Testing:**
- Explainability tests: 3 passed.
- Full project test suite: 11 passed.

**Deliverables:**
- `src/explain.py`
- `tests/test_explain.py`
- `reports/explainability.md`
- SHAP visualisations saved in `reports/figures/`

**Outcome:** Completed the explainability analysis for the selected Linear Regression model. The model remains unchanged because alternative models did not meet the predefined improvement criteria.
## Day 16 - Business Rules, Decision Support Dashboard and Testing

### Objectives
- Build a reusable business metrics layer.
- Implement rule-based business recommendations.
- Develop an interactive Streamlit decision-support dashboard.
- Integrate existing Matplotlib visualisations into the application.
- Validate the complete application using automated tests.

### What I built

**1. Business metrics layer (`src/metrics.py`)**

Implemented reusable functions for:
- Sub-category profitability metrics.
- State-level profitability metrics.
- Discount-band loss-rate analysis.
- Region and category performance metrics.

**2. Business rules engine (`src/rules.py`)**

Implemented five business rules:

| Rule | Purpose |
|---|---|
| R1 | Identify loss-making sub-categories with significant sales. |
| R2 | Flag discount bands with high transaction loss rates. |
| R3 | Identify states with negative profit margins and significant sales. |
| R4 | Identify high-revenue sub-categories with low positive margins. |
| R5 | Flag significant forecast changes requiring management review. |

Created `run_all_rules()` to combine the rule outputs into a structured recommendations DataFrame.

**3. Threshold design**

Documented the business thresholds and rationale in `reports/rules_design.md`.

The rules were validated against the actual Superstore dataset.

Expected rule results:
- R1: 3 recommendations.
- R2: 2 recommendations.
- R3: 6 recommendations.
- R4: 1 recommendation.
- R5: 0 recommendations for the current forecast.

Total: 12 recommendations.

**4. Streamlit application**

Created and enhanced the application under `app/`.

Implemented:
- Business Overview page.
- KPI cards.
- Monthly sales trend.
- Category and regional performance charts.
- Dataset filters for Year, Region and Category.
- Recommendations page.
- Recommendation severity and rule filters.
- Recommendation cards.

The Prediction and Explainable AI navigation pages are present, with their full application integrations still pending.

**5. Matplotlib integration**

Updated `src/visualise.py` so the plotting helper can return a Matplotlib figure without calling `plt.show()` or `plt.close()`.

Integrated `plot_subcategory_profitability()` into the Streamlit Business Overview page using `st.pyplot(fig)`.

The chart displays:
- Loss-making sub-categories in red.
- Positive margins below 2% in amber.
- Other margins in grey.

The chart responds to the dashboard's selected filters.

**6. Data loading**

Created `src/data.py` with a cached data-loading function.

Validation results:
- Dataset shape: 9,994 rows × 29 columns.
- Missing values: 0.
- Dataset loaded successfully.

### Testing and validation

Created dashboard tests in `tests/test_dashboard.py`.

Validated:
- KPI values against the established baseline.
- Business-rule counts against Day 16 notebook results.
- Dashboard page rendering.
- Sidebar filtering behaviour.

The complete test suite was executed using:

`python -m pytest`

**Final result: 31 tests passed.**

A Windows Matplotlib backend issue was encountered during testing. Setting `MPLBACKEND=Agg` resolved the crash. The configuration was made reproducible through the test setup.

Added `pytest.ini` with the test directory and verbose output configuration.

### Key learning outcomes
- Designing reusable analytical metrics functions.
- Translating business requirements into explicit decision rules.
- Selecting thresholds and validating rule outputs.
- Separating business logic from the presentation layer.
- Building interactive dashboards with Streamlit.
- Integrating Matplotlib figures into Streamlit.
- Writing automated tests for dashboards and business logic.
- Debugging Windows-specific testing and plotting issues.

### Files created or updated
- `src/metrics.py`
- `src/rules.py`
- `src/data.py`
- `src/visualise.py`
- `src/recommendations.py`
- `app/app.py`
- `app/charts.py`
- `app/ui.py`
- `tests/test_rules.py`
- `tests/test_dashboard.py`
- `pytest.ini`
- `reports/rules_design.md`
- `README.md`

### Remaining work
- Complete Prediction page integration.
- Complete Explainable AI page integration.
- Verify final README instructions.
- Review the complete application and repository.
- Commit and push the final Day 16 documentation and code changes.

### Interview questions I can answer
1. What is the difference between a metric and a business rule?
2. How did you select the thresholds for your business rules?
3. Why did you separate metrics, rules and recommendations into different modules?
4. How does Streamlit interact with the Python backend?
5. How do you test a Streamlit application?
6. Why is the Matplotlib `Agg` backend useful for automated testing?
7. How does the dashboard help managers move from descriptive analytics to prescriptive analytics?
# Day 17 – Shared Forecasting Pipeline, Explainability Integration and Testing

## Objectives
- Integrate a shared forecasting pipeline across the application.
- Ensure Prediction and Recommendation pages use consistent forecast calculations.
- Implement historical error-profile analysis.
- Integrate SHAP-based explainability.
- Add automated tests to validate forecasting and dashboard consistency.

## Work Completed

### 1. Shared Forecasting Pipeline
- Created `src/forecast.py` to centralize forecasting functionality.
- Implemented reusable functions for loading model artifacts, generating feature rows and forecasting the next month.
- Integrated the shared forecasting logic into `src/recommendations.py` and the Streamlit application.
- Ensured forecasts are generated for all 12 Region × Category combinations.

### 2. Forecast Error Profile
- Created `src/build_error_profile.py`.
- Generated historical residual distributions using rolling-origin validation.
- Saved the resulting error profile to `models/error_profile.json`.
- Used historical residual percentiles to provide indicative forecast ranges.

### 3. SHAP Explainability
- Integrated SHAP-based local and global explanations into the Explainable AI dashboard.
- Implemented grouped feature contributions for Region, Category, Month, Time Trend and Previous Month Sales.
- Verified SHAP additivity for all 12 forecast series.
- Generated the grouped global feature-importance chart at `reports/figures/global_shap_grouped_importance.png`.

### 4. Caching Refactor
- Removed the Streamlit dependency from `src/data.py`.
- Moved data caching into the application layer using `st.cache_data`.
- Verified that the data-loading function works independently of Streamlit.

### 5. Forecasting Parity and Bug Fix
- Added a regression test comparing the shared forecasting pipeline with the original Day 14 rolling-origin prediction.
- Identified a categorical encoding issue involving `Month_12`.
- Fixed the feature construction by explicitly preserving the training categories during inference.
- Confirmed that the Day 14 and shared feature matrices now match exactly.

## Testing and Validation

Executed the complete test suite:

`python -m pytest -v`

**Result: 42 passed in 15.84 seconds.**

Verified:
- Forecast generation for all 12 series.
- Forecast totals equal the sum of individual series.
- January 2018 baseline forecast remains consistent.
- Prediction and Recommendation pages produce matching forecasts.
- SHAP additivity across all 12 series.
- Day 14 rolling-origin prediction parity.
- Dashboard rendering and business-rule functionality.

## Files Created or Updated

**Created**
- `src/forecast.py`
- `src/build_error_profile.py`
- `models/error_profile.json`
- `tests/test_forecast.py`
- `reports/figures/global_shap_grouped_importance.png`

**Updated**
- `app/app.py`
- `src/data.py`
- `src/recommendations.py`
- `tests/test_dashboard.py`

## Challenges Faced
The shared forecasting pipeline initially produced incorrect December 2017 predictions. Investigation showed that one-hot encoding dropped the `Month_12` feature because inference data contained only December observations.

The issue was resolved by preserving the complete categorical feature definitions during inference. The resulting feature matrix matched the original Day 14 feature matrix exactly.

## Key Learning
- Importance of maintaining identical feature engineering during model training and inference.
- How categorical encoding can introduce prediction inconsistencies.
- How rolling-origin validation can evaluate time-series forecasting.
- How SHAP explains individual predictions and global model behaviour.
- Importance of regression testing when refactoring shared application logic.

## Day 17 Outcome
Successfully integrated a reusable forecasting pipeline, historical error-profile analysis and SHAP explainability into the business decision platform.

The complete automated test suite passed with **42/42 tests**.

## Next Steps
- Review and improve README documentation.
- Review project dependencies and remove unnecessary packages.
- Update architecture and data-flow documentation.
- Perform final application testing and prepare the project for presentation.
## Day 18 - Modular Streamlit Application, Analytics and Final Validation

**Date:** 31 December 2026

### 1. Objectives

- Restructure the Streamlit application into a modular architecture.
- Complete the eight dashboard pages.
- Implement consistent global filtering.
- Improve dashboard usability and presentation.
- Expand automated testing and perform final validation.
- Prepare application screenshots and update project documentation.

### 2. What I Built

**Task 1: Modular Application Architecture**

Restructured the application into separate modules:

- `app/app.py` - Main application entry point and navigation.
- `app/services.py` - Shared data loading, caching, filtering and service functions.
- `app/ui.py` - Reusable UI components.
- `app/charts.py` - Reusable chart components.
- `app/views/` - Individual dashboard page implementations.

The main application file was reduced to fewer than 100 lines.

**Task 2: Home Page**

Implemented an executive dashboard containing:

- Total Sales, Total Profit, Profit Margin and Loss Rate KPIs.
- Five dynamically generated business insights.
- Dataset scope and historical period.
- Methodology and model limitations.
- Dashboard navigation guide.

**Task 3: Sales Analytics**

Implemented:

- Monthly sales and profit trend analysis.
- Month-year heatmap.
- Annual sales and profit summaries.
- Year-over-year sales growth.
- Segment and Ship Mode breakdowns.
- Filtered monthly CSV download.

**Task 4: Product Analysis**

Implemented:

- Subcategory profitability analysis.
- Top and bottom products by profit.
- Discount-band loss-rate analysis.
- Subcategory versus discount-band heatmap.
- Product search and ranking controls.

Product aggregation uses Product ID to avoid incorrect product counts.

**Task 5: Regional Analysis**

Implemented:

- Region-category profit margin heatmap.
- State-level profitability analysis.
- Average discount comparison between profitable and loss-making states.
- Dynamic findings for the Central region.

**Task 6: Global Filter Consistency**

Implemented a shared `apply_filters()` function supporting:

- Year
- Region
- Category

Global filters apply to Business Overview, Sales Analytics, Product Analysis and Regional Analysis.

Home, Recommendations, Prediction and Explainable AI use the complete historical dataset, with explanatory notices.

**Task 7: User Experience Improvements**

- Added reusable percentage formatting.
- Improved KPI presentation.
- Improved product ranking labels and help text.
- Reviewed empty-state messages.
- Corrected text encoding issues in Prediction and Recommendations.
- Improved consistency across dashboard pages.

### 3. Important Analytical Results

| Analysis | Result |
|---|---|
| Unique Product IDs | 1,862 |
| Highest-profit product | Canon imageCLASS 2200 Advanced Copier |
| Lowest-profit product | Cubify CubeX 3D Printer Double Head Print |
| Lowest-margin subcategory | Tables: -8.56% |
| Highest discount-band loss rate | High: 100% |
| Central region weakest category | Furniture: -1.75% |
| Central region strongest category | Technology: 19.77% |
| Negative-profit states average discount | 33.57% |
| Positive-profit states average discount | 4.24% |
| Monthly analytics records | 48 months |

### 4. Automated Testing

Expanded the test suite with:

- `tests/test_metrics.py`
- `tests/test_analytics.py`

Extended dashboard tests to verify Home page rendering and navigation across the new analytics pages.

**Final test execution:**

```powershell
python -m pytest -v -p no:unraisableexception
```

| Result | Count |
|---|---:|
| Tests collected | 62 |
| Passed | 62 |
| Failed | 0 |
| Skipped | 0 |

Execution time: 16.48 seconds.

### 5. Syntax Validation

Executed:

```powershell
python -m compileall -q app src tests
```

Result: Passed without syntax errors.

Also searched the application for common text-encoding corruption patterns and corrected the remaining issues.

### 6. Errors Encountered and Fixes

1. **Python module import errors in pytest:** Corrected test import paths to match the application's local module import structure.
2. **Streamlit AppTest radio selection errors:** Identified that additional page-specific radio widgets change widget ordering. Updated the test to locate the Navigation widget by its label.
3. **Home page title assertion:** Removed an unsupported assumption about Streamlit AppTest exposing title elements and verified KPI rendering instead.
4. **Text encoding corruption:** Corrected corrupted Unicode characters in Prediction and Recommendations modules and verified that no matching encoding patterns remained.

### 7. Documentation and Screenshots

- Prepared updated README documentation covering all eight dashboard pages.
- Updated application architecture and repository structure.
- Updated automated testing documentation to 62 passing tests.
- Captured screenshots of all eight dashboard pages.
- Identified two screenshots requiring recapture after encoding corrections: Recommendations and Prediction.
- Prepared the updated development journal.

### 8. What I Learned

- How to organise a Streamlit application using modular architecture.
- How to separate application services, UI components and page logic.
- How to implement reusable filtering functions.
- How to validate analytical functions using baseline values.
- How to test Streamlit navigation using AppTest.
- How widget ordering can affect automated UI tests.
- How to identify and correct Unicode encoding corruption.
- How to test an analytics application using unit and integration tests.

### 9. Pending Tasks

- Recapture the corrected Recommendations and Prediction screenshots.
- Verify all eight screenshot files in `reports/figures/`.
- Replace the repository README with the final updated version.
- Run the complete test suite after final documentation and application changes.
- Review Git changes.
- Commit and push the completed Day 18 work to GitHub.

### 10. Day 18 Status

**Development and testing completed.** Final screenshot replacement, README integration and GitHub update remain pending.

### 11. Interview Questions I Can Answer

1. Why is modular architecture useful in a Streamlit application?
2. How does a shared filtering function improve maintainability?
3. What is the difference between unit testing and integration testing?
4. How does Streamlit AppTest validate page rendering?
5. Why should product-level aggregation use a unique Product ID?
6. How can discount levels affect retail profitability?
7. What is the difference between global and local SHAP explanations?
8. Why should historical forecast residuals not automatically be treated as guaranteed prediction intervals?
## Day 19: Data Reliability, Test Integrity and CI Verification

### 1. Objectives
- Strengthen data-quality and validation tests.
- Verify business-rule boundary conditions.
- Independently reconcile cleaned data against the raw dataset.
- Test model prediction and forecast validation.
- Verify test integrity and detect duplicate test definitions.
- Configure automated testing through GitHub Actions.
- Verify the project from a fresh Git clone.

### 2. Implementation Completed
- Added independent raw-data reconciliation tests.
- Added data-quality and business-rule boundary tests.
- Added forecast validation and prediction tests.
- Added test-integrity checks.
- Implemented dataset-dependent pytest markers to handle missing datasets.
- Configured GitHub Actions for automated testing and coverage reporting.
- Created reports documenting test plans, business-rule boundaries, reconciliation and bug injection.

### 3. Testing Results

**Original development environment:**
- Tests passed: 180
- Tests failed: 0
- Total coverage: 85%

**Fresh-clone environment:**
- Tests passed: 127
- Tests skipped: 53
- Tests failed: 0
- Coverage without datasets: 45%

The skipped tests required local datasets, which are intentionally excluded from Git.

### 4. Mutation Testing
Injected three deliberate defects into business rules:
- Changed an R2 boundary operator.
- Changed an R1 boundary operator.
- Changed an R5 boundary operator.

All three defects were detected by the relevant tests. Original business-rule implementations were restored and verified.

### 5. CI Verification
- Configured GitHub Actions using Python 3.14.
- Installed project dependencies and pytest-cov in CI.
- Executed the automated test suite.
- Confirmed that the GitHub Actions workflow completed successfully.

### 6. Fresh-Clone Verification
- Cloned the repository into a separate temporary directory.
- Created a fresh virtual environment.
- Installed dependencies independently.
- Verified that the test suite runs without the original local datasets.
- Recorded the results in `reports/fresh_clone_verification.md`.

### 7. What I Learned
- How to test data reliability independently.
- How to design tests for exact business-rule boundaries.
- How mutation testing identifies weaknesses in test cases.
- How to reconcile raw and cleaned datasets.
- How to handle dataset-dependent tests.
- How to measure test coverage.
- How to configure continuous integration using GitHub Actions.
- Why fresh-clone verification matters for reproducibility.

### 8. Day 19 Status

**Testing, CI verification and fresh-clone verification completed.**

The full-dataset test suite passed with 85% coverage, and the independent fresh-clone test run completed with zero failures.