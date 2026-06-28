# Business Analytics Dashboard – SQL, Python & Power BI

## Project Overview

This project is an end-to-end business analytics dashboard built using Python, MySQL, SQL, and Power BI.  
The goal is to analyze retail sales data and generate business insights related to revenue, profit, customers, products, regions, shipping performance, discounts, and profitability.

The project simulates a realistic business intelligence workflow where raw data is cleaned, prepared, stored in a SQL database, analyzed with SQL queries, and visualized in an interactive Power BI dashboard.

## Business Problem

A retail company wants to improve its reporting and decision-making process.  
Management needs answers to questions such as:

- How much revenue and profit did the company generate?
- Which regions and markets perform best?
- Which product categories and sub-categories generate the most revenue?
- Which products are profitable or loss-making?
- Who are the top customers?
- How do discounts affect profitability?
- Which shipping modes are connected with higher profit or longer delivery times?

## Dataset

The project uses the Global Superstore dataset, which contains retail order data including:

- Orders
- Customers
- Products
- Sales
- Profit
- Discounts
- Shipping information
- Regions and markets

The cleaned dataset contains 51,290 rows.

## Tools Used

- Python
- pandas
- MySQL
- MySQL Workbench
- SQL
- Power BI Desktop
- Git / GitHub
- VS Code

## Project Workflow

1. Loaded the raw CSV dataset using Python.
2. Checked missing values, duplicates, column names, and data types.
3. Cleaned the dataset using pandas.
4. Removed unnecessary columns with too many missing values.
5. Converted date columns into proper date format.
6. Created calculated business columns:
   - shipping_days
   - order_year
   - order_month
   - order_month_name
   - profit_margin
   - profit_category
7. Saved the cleaned dataset as a new CSV file.
8. Designed a MySQL table schema.
9. Imported the cleaned dataset into MySQL.
10. Wrote SQL queries for business KPIs and insights.
11. Built a 3-page Power BI dashboard.
12. Exported dashboard screenshots for documentation.

## SQL Analysis

The SQL analysis includes queries for:

- Executive KPI overview
- Revenue and profit by region
- Revenue and profit by product category
- Monthly revenue and profit trend
- Top customers by revenue
- Top products by profit
- High-revenue products with negative profit
- Shipping performance by ship mode
- Discount impact on profit
- Profit category summary

## Power BI Dashboard

The Power BI dashboard contains three pages:

### 1. Executive Overview

Includes:

- Total Revenue
- Total Profit
- Total Orders
- Total Customers
- Profit Margin
- Monthly Revenue Trend
- Profit by Region
- Revenue by Category
- Revenue by Customer Segment
- Year and Market slicers

### 2. Product & Customer Analysis

Includes:

- Revenue by Sub-Category
- Top 10 Products by Profit
- Top 10 Customers by Revenue
- Products with Negative Profit
- Year and Category slicers

### 3. Operations & Profitability

Includes:

- Average Shipping Days by Ship Mode
- Revenue by Profit Category
- Profit by Discount Level
- Profit by Ship Mode
- Year and Ship Mode slicers

## Key Insights

- The company generated approximately 12.64M in total revenue and 1.47M in total profit.
- The dataset contains 25,035 unique orders and 1,590 unique customers.
- High-discount orders are connected with negative profit, showing that discount strategy has a strong impact on profitability.
- Some products generate high revenue but negative profit, proving that revenue alone is not enough to evaluate business performance.
- Shipping performance differs by ship mode, making it useful to compare shipping time and profitability together.

## Dashboard Screenshots

### Executive Overview

![Executive Overview](screenshots/executive_overview.png)

### Product & Customer Analysis

![Product & Customer Analysis](screenshots/product_customer_analysis.png)

### Operations & Profitability

![Operations & Profitability](screenshots/operations_profitability.png)

## Project Structure

```text
business-analytics-dashboard/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│   └── data_cleaning.ipynb
│
├── sql/
│   ├── create_tables.sql
│   └── business_queries.sql
│
├── scripts/
│   └── import_to_mysql.py
│
├── powerbi/
│   └── business_analytics_dashboard.pbix
│
├── screenshots/
│   ├── executive_overview.png
│   ├── product_customer_analysis.png
│   └── operations_profitability.png
│
├── README.md
└── requirements.txt