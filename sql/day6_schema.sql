
-- ============================================================
-- DAY 6: NORMALISED DATABASE SCHEMA
-- Database: superstore_db
-- Source: Sample Superstore dataset
-- ============================================================

USE superstore_db;

-- 1. CUSTOMERS
CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(10) NOT NULL,
    customer_name VARCHAR(100) NOT NULL,
    segment VARCHAR(30) DEFAULT NULL,
    PRIMARY KEY (customer_id)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;


-- 2. PRODUCTS
CREATE TABLE IF NOT EXISTS products (
    product_key INT NOT NULL AUTO_INCREMENT,
    product_id VARCHAR(20) NOT NULL,
    product_name VARCHAR(255) NOT NULL,
    category VARCHAR(50) DEFAULT NULL,
    sub_category VARCHAR(50) DEFAULT NULL,
    PRIMARY KEY (product_key)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;


-- 3. ORDERS
CREATE TABLE IF NOT EXISTS orders (
    order_id VARCHAR(14) NOT NULL,
    order_date DATE NOT NULL,
    ship_date DATE NOT NULL,
    ship_mode VARCHAR(30) DEFAULT NULL,
    customer_id VARCHAR(10) NOT NULL,
    city VARCHAR(100) DEFAULT NULL,
    state VARCHAR(100) DEFAULT NULL,
    postal_code CHAR(5) DEFAULT NULL,
    region VARCHAR(20) DEFAULT NULL,
    PRIMARY KEY (order_id),
    KEY fk_orders_customers (customer_id),
    CONSTRAINT fk_orders_customers
        FOREIGN KEY (customer_id)
        REFERENCES customers (customer_id)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;


-- 4. ORDER ITEMS
CREATE TABLE IF NOT EXISTS order_items (
    row_id INT NOT NULL,
    order_id VARCHAR(14) NOT NULL,
    product_key INT NOT NULL,
    sales DECIMAL(12,4) DEFAULT NULL,
    quantity INT DEFAULT NULL,
    discount DECIMAL(4,2) DEFAULT NULL,
    profit DECIMAL(12,4) DEFAULT NULL,
    is_loss TINYINT(1) DEFAULT NULL,
    PRIMARY KEY (row_id),
    KEY fk_items_orders (order_id),
    KEY fk_items_products (product_key),
    CONSTRAINT fk_items_orders
        FOREIGN KEY (order_id)
        REFERENCES orders (order_id),
    CONSTRAINT fk_items_products
        FOREIGN KEY (product_key)
        REFERENCES products (product_key)
) ENGINE=InnoDB
  DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;


-- ============================================================
-- END OF NORMALISED DATABASE SCHEMA
-- ============================================================
