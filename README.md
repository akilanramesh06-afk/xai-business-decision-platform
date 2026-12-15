# XAI Business Decision Platform

An Explainable AI (XAI) platform for analysing retail sales, understanding profitability, forecasting monthly sales, and supporting data-driven business decisions.

## Target user

Regional sales managers at a retail company, with business analysts as secondary users.

## Dataset

- **Name:** Sample - Superstore
- **Expected local filename:** `Sample - Superstore.csv`
- **Currency:** US dollars (USD)
- **Expected project location:** `data/raw/Sample - Superstore.csv`

Download the dataset from the same Kaggle page used during project setup. Add the exact dataset URL here after checking the dataset's licence.

The inspected dataset contains 9,994 rows and 21 columns. Its fields cover orders, shipping, customers, products, sales, quantity, discount, and profit.

**Data licence:** Redistribution terms have not yet been verified. Do not commit `data/raw/` or derived copies under `data/clean/` until the licence permits redistribution. If redistribution is not permitted, keep those folders out of Git and document the download source here.

## Technology stack

- Python, Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn, SHAP (planned for explainable modelling)
- MySQL (planned)
- Streamlit (planned)
- Power BI (planned)
- Jupyter Notebook, Git, and GitHub

## Setup

Open PowerShell in the project root.

Create a virtual environment:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run data cleaning

From the project root:

```powershell
python src/clean.py
```

Check `src/clean.py` for the expected input and output paths before running it.

## Current progress

Days 1-4 cover project setup, dataset inspection, Python practice, Pandas analysis, and data-cleaning work. Verify each task locally before marking it complete.

Next: finish and validate cleaning, then proceed to exploratory data analysis (EDA), SQL integration, monthly sales forecasting, explainability, and the Streamlit application.

Forecasting, SHAP explanations, SQL integration, dashboards, and the Streamlit application are planned work, not completed features.

## MySQL Database Setup and Data Import

Follow this execution order when setting up the MySQL database:

1. Open MySQL Workbench and connect to the local MySQL Server.
2. Open `sql/day5_queries.sql`.
3. Execute the database creation and `CREATE TABLE sales` statements (Task 2).
4. Confirm that the `sales` table exists using `SHOW TABLES;`.
5. Configure the database credentials in the root `.env` file using `.env.example` as a reference.
6. Activate the Python virtual environment and install the required dependencies.
7. Run the Python loader:

   ```bash
   python src/load_to_mysql.py
   ```

8. Verify the imported records using the SQL verification queries.

**Important:** Create the `sales` table before running the Python loader. The loader inserts records into the existing table and does not create the schema.