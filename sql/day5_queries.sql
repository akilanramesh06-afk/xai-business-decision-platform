
-- =====================================================
-- XAI BUSINESS DECISION PLATFORM
-- DAY 5: MYSQL DATABASE AND BUSINESS ANALYSIS
-- =====================================================

-- TASK 1: CREATE DATABASE

CREATE DATABASE IF NOT EXISTS superstore_db;

USE superstore_db;


-- TASK 2: CREATE SALES TABLE

CREATE TABLE IF NOT EXISTS sales (
    row_id INT PRIMARY KEY,
    order_id VARCHAR(14) NOT NULL,
    order_date DATE NOT NULL,
    ship_date DATE NOT NULL,
    ship_mode VARCHAR(30),
    customer_id VARCHAR(10),
    customer_name VARCHAR(100),
    segment VARCHAR(30),
    country VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code CHAR(5),
    region VARCHAR(20),
    product_id VARCHAR(20),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name VARCHAR(255),
    sales DECIMAL(12,4),
    quantity INT,
    discount DECIMAL(4,2),
    profit DECIMAL(12,4),
    order_year SMALLINT,
    order_month_number TINYINT,
    month_name VARCHAR(15),
    order_month_date DATE,
    shipping_days TINYINT,
    is_loss TINYINT(1),
    is_extreme_value TINYINT(1)
);


-- TASK 4: DATA IMPORT VERIFICATION

SELECT COUNT(*) AS total_rows
FROM sales;

SELECT ROUND(SUM(sales), 2) AS total_sales
FROM sales;

SELECT COUNT(*) AS loss_transactions
FROM sales
WHERE profit < 0;

SELECT COUNT(*) AS invalid_postal_codes
FROM sales
WHERE postal_code IS NOT NULL
  AND CHAR_LENGTH(postal_code) <> 5;

SELECT MIN(order_date) AS earliest_order,
       MAX(order_date) AS latest_order
FROM sales;


-- TASK 5: BUSINESS ANALYSIS QUERIES

-- 1A. First 10 rows
SELECT *
FROM sales
LIMIT 10;

-- 1B. Distinct regions
SELECT DISTINCT region
FROM sales
ORDER BY region;

-- 1C. Distinct segments
SELECT DISTINCT segment
FROM sales
ORDER BY segment;

-- 1D. Distinct categories
SELECT DISTINCT category
FROM sales
ORDER BY category;


-- 2. Overall business performance
SELECT
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales;


-- 3. Sales and profit by region
SELECT
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY region
ORDER BY total_sales DESC;


-- 4. Profit and profit margin by category
SELECT
    category,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit) / NULLIF(SUM(sales), 0) * 100, 2)
        AS profit_margin_percentage
FROM sales
GROUP BY category
ORDER BY profit_margin_percentage DESC;


-- 5. Top 10 products by sales
-- 5A. Top 10 products by sales
SELECT
    product_name,
    ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;

SELECT
    product_name,
    COUNT(DISTINCT product_id) AS product_id_count
FROM sales
GROUP BY product_name
HAVING COUNT(DISTINCT product_id) > 1
ORDER BY product_id_count DESC;

-- 6. Sub-categories with negative total profit
SELECT
    sub_category,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY sub_category
HAVING SUM(profit) < 0
ORDER BY total_profit ASC;

-- 6B. Negative-profit subquery approach
SELECT *
FROM (
    SELECT
        sub_category,
        ROUND(SUM(profit), 2) AS total_profit
    FROM sales
    GROUP BY sub_category
) AS subcategory_profit
WHERE total_profit < 0
ORDER BY total_profit ASC;

-- 7. Sales per year
SELECT
    order_year,
    ROUND(SUM(sales), 2) AS annual_sales
FROM sales
GROUP BY order_year
ORDER BY order_year;


-- 8. States with more than 100 orders and negative profit
SELECT
    state,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY state
HAVING COUNT(DISTINCT order_id) > 100
   AND SUM(profit) < 0
ORDER BY total_profit ASC;


-- 9. Loss transactions grouped by discount level
SELECT
    discount,
    COUNT(*) AS total_rows,
    SUM(is_loss) AS loss_rows,
    ROUND(
        SUM(is_loss) / COUNT(*) * 100,
        2
    ) AS loss_rate_pct
FROM sales
GROUP BY discount
ORDER BY discount;

-- 10. Average discount for loss-making and profitable rows
SELECT
    is_loss,
    CASE
        WHEN is_loss = 1 THEN 'Loss'
        ELSE 'Profit'
    END AS transaction_status,
    ROUND(AVG(discount), 4) AS average_discount
FROM sales
GROUP BY is_loss
ORDER BY is_loss;

SELECT
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
FROM sales
GROUP BY region
ORDER BY profit_margin_pct DESC;

-- 12. Top 5 customers by sales
SELECT
    customer_id,
    customer_name,
    ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY customer_id, customer_name
ORDER BY total_sales DESC
LIMIT 5;

-- 13. Top 5 customers by loss amount
SELECT
    customer_id,
    customer_name,
    ROUND(SUM(profit), 2) AS net_profit,
    ROUND(
        SUM(CASE WHEN profit < 0 THEN -profit ELSE 0 END),
        2
    ) AS total_loss_amount,
    COUNT(CASE WHEN profit < 0 THEN 1 END) AS loss_transactions
FROM sales
GROUP BY customer_id, customer_name
ORDER BY total_loss_amount DESC
LIMIT 5;

-- 14. Monthly sales performance across all years
SELECT
    order_month_number,
    month_name,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY order_month_number, month_name
ORDER BY total_sales DESC;

SELECT
    COUNT(*) AS total_records,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(is_loss) AS loss_records
FROM sales;

