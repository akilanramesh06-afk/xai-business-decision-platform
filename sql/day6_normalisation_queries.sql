SELECT
    c.segment,
    COUNT(oi.row_id) AS total_transactions,
    ROUND(SUM(oi.sales), 2) AS total_sales,
    ROUND(SUM(oi.profit), 2) AS total_profit,
    ROUND(
        SUM(oi.profit) / SUM(oi.sales) * 100,
        2
    ) AS profit_margin_pct
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY c.segment
ORDER BY total_sales DESC;

SELECT
    p.product_name,
    p.category,
    p.sub_category,
    ROUND(SUM(oi.sales), 2) AS total_sales,
    ROUND(SUM(oi.profit), 2) AS total_profit
FROM products p
JOIN order_items oi
    ON p.product_key = oi.product_key
GROUP BY
    p.product_key,
    p.product_name,
    p.category,
    p.sub_category
ORDER BY total_sales DESC
LIMIT 10;

-- Query 3: Monthly revenue and month-over-month growth

WITH monthly_sales AS (
    SELECT
        CAST(
            DATE_SUB(
                o.order_date,
                INTERVAL DAYOFMONTH(o.order_date) - 1 DAY
            ) AS DATE
        ) AS sales_month,
        SUM(oi.sales) AS total_sales
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY
        CAST(
            DATE_SUB(
                o.order_date,
                INTERVAL DAYOFMONTH(o.order_date) - 1 DAY
            ) AS DATE
        )
),
prev_sales AS (
    SELECT
        sales_month,
        total_sales,
        LAG(total_sales) OVER (
            ORDER BY sales_month
        ) AS previous_month_sales
    FROM monthly_sales
)
SELECT
    sales_month,
    ROUND(total_sales, 2) AS total_sales,
    ROUND(
        total_sales - previous_month_sales, 2
    ) AS mom_change,
    ROUND(
        (total_sales - previous_month_sales)
        / NULLIF(previous_month_sales, 0) * 100,
        2
    ) AS mom_change_pct
FROM prev_sales
ORDER BY sales_month;


WITH region_sales AS (
    SELECT
        o.region,
        SUM(oi.sales) AS total_sales,
        SUM(oi.profit) AS total_profit
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY o.region
)
SELECT
    region,
    ROUND(total_sales, 2) AS total_sales,
    ROUND(total_profit, 2) AS total_profit,
    ROUND(
        total_profit / total_sales * 100, 2
    ) AS profit_margin_pct,
    ROUND(
        total_sales / SUM(total_sales) OVER () * 100, 2
    ) AS sales_share_pct
FROM region_sales
ORDER BY total_sales DESC;


WITH product_profit AS (
    SELECT
        p.product_key,
        p.product_name,
        p.category,
        SUM(oi.profit) AS total_profit
    FROM products p
    JOIN order_items oi
        ON p.product_key = oi.product_key
    GROUP BY
        p.product_key,
        p.product_name,
        p.category
),
ranked_products AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY total_profit DESC
        ) AS product_rank
    FROM product_profit
)
SELECT
    category,
    product_rank,
    product_name,
    ROUND(total_profit, 2) AS total_profit
FROM ranked_products
WHERE product_rank <= 3
ORDER BY category, product_rank;


SELECT
    c.customer_id,
    c.customer_name,
    c.segment
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
)
AND NOT EXISTS (
    SELECT 1
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.customer_id = c.customer_id
      AND oi.profit < 0
)
ORDER BY c.customer_name;


-- Query 7: Classify sub-categories by profitability

WITH subcategory_metrics AS (
    SELECT
        p.sub_category,
        SUM(oi.sales) AS total_sales,
        SUM(oi.profit) AS total_profit
    FROM products p
    JOIN order_items oi
        ON p.product_key = oi.product_key
    GROUP BY p.sub_category
),
subcategory_margin AS (
    SELECT
        sub_category,
        total_sales,
        total_profit,
        total_profit / NULLIF(total_sales, 0) AS margin
    FROM subcategory_metrics
)
SELECT
    sub_category,
    ROUND(total_sales, 2) AS total_sales,
    ROUND(total_profit, 2) AS total_profit,
    ROUND(margin * 100, 2) AS profit_margin_pct,
    CASE
        WHEN margin < 0 THEN 'Loss-making'
        WHEN margin <= 0.10 THEN 'Low margin'
        ELSE 'Healthy'
    END AS performance_label
FROM subcategory_margin
ORDER BY margin;


WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(o.order_date, '%Y-%m-01') AS sales_month,
        SUM(oi.sales) AS total_sales
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY DATE_FORMAT(o.order_date, '%Y-%m-01')
)
SELECT
    sales_month,
    ROUND(total_sales, 2) AS monthly_sales,
    ROUND(
        SUM(total_sales) OVER (
            ORDER BY sales_month
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ), 2
    ) AS running_total_sales
FROM monthly_sales
ORDER BY sales_month;

