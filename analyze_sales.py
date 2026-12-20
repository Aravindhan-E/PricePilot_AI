import pandas as pd
from pathlib import Path
from pricing_tools import calculate_profit, suggest_price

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

print("\n--- PricePilot AI Recommendations ---")

for _,row in summary.iterrows():
    profit = calculate_profit(row["cost_price"],row["current_price"])
    new_price,reason = suggest_price(row["cost_price"],row["current_price"],row["stock_left"],row["competitor_price"],row["avg_daily_sales"],)

    print(f"\nProduct: {row['product_name']} ({row['product_id']})")
    print(f"Current Price: {row['current_price']} | Profit per unit: {profit}")
    print(f"Suggested Price: {new_price} | Reason: {reason}")


