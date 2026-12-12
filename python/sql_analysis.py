
import sqlite3
import pandas as pd
import os

# Database path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "ecommerce.db")

# Connect database
conn = sqlite3.connect(DB_PATH)

# Check available tables
query = """
SELECT name
FROM sqlite_master
WHERE type='table';
"""

tables = pd.read_sql_query(query, conn)

print("Available Tables:")
print(tables)

# Total Orders
query = "SELECT COUNT(*) AS total_orders FROM orders;"
print("\nTotal Orders:")
print(pd.read_sql_query(query, conn))

# Total Customers
query = "SELECT COUNT(*) AS total_customers FROM customers;"
print("\nTotal Customers:")
print(pd.read_sql_query(query, conn))

# Total Products
query = "SELECT COUNT(*) AS total_products FROM products;"
print("\nTotal Products:")
print(pd.read_sql_query(query, conn))

# Total Sellers
query = "SELECT COUNT(*) AS total_sellers FROM sellers;"
print("\nTotal Sellers:")
print(pd.read_sql_query(query, conn))


# Total Revenue
query = "SELECT SUM(payment_value) AS total_revenue FROM payments;"
print("\nTotal Revenue:")
print(pd.read_sql_query(query, conn))


# Average Order Value
query = """
SELECT AVG(order_total) AS average_order_value
FROM (
    SELECT order_id, SUM(payment_value) AS order_total
    FROM payments
    GROUP BY order_id
);
"""
print("\nAverage Order Value:")
print(pd.read_sql_query(query, conn))

# Monthly Sales Analysis
query = """
SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(p.payment_value), 2) AS monthly_sales
FROM orders o
JOIN payments p
ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY month;
"""

print("\nMonthly Sales Analysis:")
print(pd.read_sql_query(query, conn))

# Category-wise Sales Analysis

query = """
SELECT
    COALESCE(p.product_category_name, 'Unknown') AS category,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_sales DESC
LIMIT 10;
"""

print("\nTop 10 Product Categories by Sales:")
print(pd.read_sql_query(query, conn))

# Customer Analysis - Top 10 Customers by Orders

query = """
SELECT
    c.customer_id,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_id
ORDER BY total_orders DESC
LIMIT 10;
"""

print("\nTop 10 Customers by Orders:")
print(pd.read_sql_query(query, conn))

# Customer State-wise Analysis

query = """
SELECT
    customer_state,
    COUNT(customer_id) AS total_customers
FROM customers
GROUP BY customer_state
ORDER BY total_customers DESC
LIMIT 10;
"""

print("\nTop 10 States by Customers:")
print(pd.read_sql_query(query, conn))

# Seller Analysis - Top 10 Sellers

query = """
SELECT
    oi.seller_id,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM order_items oi
GROUP BY oi.seller_id
ORDER BY total_sales DESC
LIMIT 10;
"""

print("\nTop 10 Sellers by Sales:")
print(pd.read_sql_query(query, conn))





conn.close()
