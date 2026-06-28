CREATE DATABASE IF NOT EXISTS business_analytics_db;

USE business_analytics_db;

DROP TABLE IF EXISTS superstore_orders;

CREATE TABLE superstore_orders (
    row_id INT PRIMARY KEY,
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(100),
    segment VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100),
    market VARCHAR(50),
    region VARCHAR(50),
    product_id VARCHAR(50),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name TEXT,
    sales DECIMAL(12,2),
    quantity INT,
    discount DECIMAL(5,2),
    profit DECIMAL(12,2),
    shipping_cost DECIMAL(12,2),
    order_priority VARCHAR(50),
    shipping_days INT,
    order_year INT,
    order_month INT,
    order_month_name VARCHAR(20),
    profit_margin DECIMAL(10,4),
    profit_category VARCHAR(50)
);