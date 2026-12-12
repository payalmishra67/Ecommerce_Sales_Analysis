import pandas as pd
import sqlite3

# Create database
conn = sqlite3.connect("ecommerce.db")

# Load datasets
customers = pd.read_csv("dataset/olist_customers_dataset.csv")
orders = pd.read_csv("dataset/olist_orders_dataset.csv")
order_items = pd.read_csv("dataset/olist_order_items_dataset.csv")
payments = pd.read_csv("dataset/olist_order_payments_dataset.csv")
products = pd.read_csv("dataset/olist_products_cleaned.csv")
sellers = pd.read_csv("dataset/olist_sellers_dataset.csv")
reviews = pd.read_csv("dataset/olist_reviews_cleaned.csv")

# Import datasets into SQLite
customers.to_sql("customers", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)
order_items.to_sql("order_items", conn, if_exists="replace", index=False)
payments.to_sql("payments", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)
sellers.to_sql("sellers", conn, if_exists="replace", index=False)
reviews.to_sql("reviews", conn, if_exists="replace", index=False)

print("All datasets imported successfully!")

conn.close()