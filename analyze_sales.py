import pandas as pd
from pathlib import Path

# Get the location of our main project folder
project_directory = Path(__file__).resolve().parent

# Locate both CSV files
sales_path = project_directory / "data" / "sales_data.csv"
products_path = project_directory / "data" / "products.csv"

# Load both files
sales_df = pd.read_csv(sales_path)
products_df = pd.read_csv(products_path)

# Sort by date so oldest is at the top and newest is at the bottom
sales_df = sales_df.sort_values("date",ascending=False)

# Summarise demand per product
demand = sales_df.groupby(["product_id", "product_name"]).agg(
    total_units_sold=("units_sold", "sum"),
    avg_daily_sales=("units_sold", "mean"),
).reset_index()

# print(demand)

demand["avg_daily_sales"] = demand["avg_daily_sales"].round(3)

# Merge product details with sales demand
summary = pd.merge(products_df, demand)

print(summary.to_string(index=True))
