import pandas as pd
import mysql.connector

# 1. Load cleaned CSV
df = pd.read_csv("data/cleaned/superstore_cleaned.csv")

# 2. Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",  # Replace with your MySQL password
    database="business_analytics_db"
)

cursor = connection.cursor()

# 3. Empty the table first
cursor.execute("TRUNCATE TABLE superstore_orders")

# 4. Insert data row by row
insert_query = """
INSERT INTO superstore_orders (
    row_id, order_id, order_date, ship_date, ship_mode,
    customer_id, customer_name, segment, city, state, country,
    market, region, product_id, category, sub_category, product_name,
    sales, quantity, discount, profit, shipping_cost, order_priority,
    shipping_days, order_year, order_month, order_month_name,
    profit_margin, profit_category
)
VALUES (
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s,
    %s, %s
)
"""

data = [tuple(row) for row in df.values]

cursor.executemany(insert_query, data)

# 5. Save changes
connection.commit()

print(f"Inserted {cursor.rowcount} rows into MySQL.")

cursor.close()
connection.close()