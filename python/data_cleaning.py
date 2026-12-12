
import pandas as pd
import os

# Dataset folder path
DATA_PATH = "dataset"

# Load datasets
customers = pd.read_csv(os.path.join(DATA_PATH, "olist_customers_dataset.csv"))
orders = pd.read_csv(os.path.join(DATA_PATH, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(DATA_PATH, "olist_order_items_dataset.csv"))
payments = pd.read_csv(os.path.join(DATA_PATH, "olist_order_payments_dataset.csv"))
products = pd.read_csv(os.path.join(DATA_PATH, "olist_products_dataset.csv"))
sellers = pd.read_csv(os.path.join(DATA_PATH, "olist_sellers_dataset.csv"))
reviews = pd.read_csv(os.path.join(DATA_PATH, "olist_order_reviews_dataset.csv"))

# Check missing values
datasets = {
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Payments": payments,
    "Products": products,
    "Sellers": sellers,
    "Reviews": reviews
}

for name, df in datasets.items():
    print("\n", name)
    print("Missing Values:")
    print(df.isnull().sum())
    print("Duplicate Rows:", df.duplicated().sum())
# Handle missing values in Products

products["product_category_name"] = products["product_category_name"].fillna("Unknown")

numeric_columns = [
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

for col in numeric_columns:
    products[col] = products[col].fillna(products[col].median())


# Handle missing values in Reviews

reviews["review_comment_title"] = reviews["review_comment_title"].fillna("No Title")

reviews["review_comment_message"] = reviews["review_comment_message"].fillna("No Comment")


# Check missing values again

print("\nProducts Missing Values:")
print(products.isnull().sum())

print("\nReviews Missing Values:")
print(reviews.isnull().sum())


# Save cleaned datasets

products.to_csv("dataset/olist_products_cleaned.csv", index=False)

reviews.to_csv("dataset/olist_reviews_cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")