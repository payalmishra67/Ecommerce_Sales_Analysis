
import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "ecommerce.db")
OUTPUT_PATH = os.path.join(BASE_DIR, "ecommerce_analysis.xlsx")

conn = sqlite3.connect(DB_PATH)

queries = {
    "Top States": """
        SELECT customer_state,
               COUNT(DISTINCT customer_id) AS total_customers
        FROM customers
        GROUP BY customer_state
        ORDER BY total_customers DESC
        LIMIT 10
    """,

    "Top Sellers": """
        SELECT seller_id,
               COUNT(DISTINCT order_id) AS total_orders,
               ROUND(SUM(price), 2) AS total_sales
        FROM order_items
        GROUP BY seller_id
        ORDER BY total_sales DESC
        LIMIT 10
    """,

    "Top Categories": """
        SELECT p.product_category_name,
               ROUND(SUM(oi.price), 2) AS total_sales
        FROM order_items oi
        JOIN products p
        ON oi.product_id = p.product_id
        GROUP BY p.product_category_name
        ORDER BY total_sales DESC
        LIMIT 10
    """
}

with pd.ExcelWriter(OUTPUT_PATH, engine="openpyxl") as writer:
    for sheet_name, query in queries.items():
        df = pd.read_sql_query(query, conn)
        df.to_excel(writer, sheet_name=sheet_name, index=False)

conn.close()

print("Excel report exported successfully!")
print("File saved at:", OUTPUT_PATH)
