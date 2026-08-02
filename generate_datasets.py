import pandas as pd
import random
from datetime import datetime, timedelta

# Product Information
products = {
    "Laptop": {
        "Category": "Electronics",
        "Price": 50000,
        "Inventory_Min": 50,
        "Inventory_Max": 150,
        "Units_Min": 2,
        "Units_Max": 15
    },
    "Mobile": {
        "Category": "Electronics",
        "Price": 25000,
        "Inventory_Min": 200,
        "Inventory_Max": 500,
        "Units_Min": 10,
        "Units_Max": 40
    },
    "TV": {
        "Category": "Electronics",
        "Price": 40000,
        "Inventory_Min": 30,
        "Inventory_Max": 100,
        "Units_Min": 1,
        "Units_Max": 10
    },
    "Headphones": {
        "Category": "Accessories",
        "Price": 3000,
        "Inventory_Min": 500,
        "Inventory_Max": 1000,
        "Units_Min": 30,
        "Units_Max": 100
    },
    "Smart Watch": {
        "Category": "Wearables",
        "Price": 8000,
        "Inventory_Min": 100,
        "Inventory_Max": 300,
        "Units_Min": 5,
        "Units_Max": 30
    },
    "Tablet": {
        "Category": "Electronics",
        "Price": 20000,
        "Inventory_Min": 80,
        "Inventory_Max": 250,
        "Units_Min": 3,
        "Units_Max": 20
    }
}

regions = ["North", "South", "East", "West"]

start_date = datetime(2025, 1, 1)

records = []

# Generate 365 days of data
for day in range(365):

    current_date = start_date + timedelta(days=day)

    # Daily sales for each product
    for product in products:

        details = products[product]

        category = details["Category"]
        unit_price = details["Price"]

        inventory = random.randint(
            details["Inventory_Min"],
            details["Inventory_Max"]
        )

        units_sold = random.randint(
            details["Units_Min"],
            details["Units_Max"]
        )

        marketing_spend = random.randint(5000, 50000)

        discount = random.randint(0, 30)

        customer_visits = random.randint(100, 1000)

        holiday = random.choice(["Yes", "No"])

        region = random.choice(regions)

        revenue = unit_price * units_sold

        records.append([
            current_date.date(),
            product,
            category,
            region,
            unit_price,
            inventory,
            units_sold,
            marketing_spend,
            discount,
            customer_visits,
            holiday,
            revenue
        ])

columns = [
    "Date",
    "Product",
    "Category",
    "Region",
    "Unit_Price",
    "Inventory",
    "Units_Sold",
    "Marketing_Spend",
    "Discount",
    "Customer_Visits",
    "Holiday",
    "Revenue"
]

df = pd.DataFrame(records, columns=columns)

df.to_csv("data/sales_data.csv", index=False)

print(df.head())

print("\nDataset Created Successfully!")
print("Total Records:", len(df))