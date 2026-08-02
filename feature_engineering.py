import pandas as pd

# ---------------------------------------
# Read Dataset
# ---------------------------------------

df = pd.read_csv("data/sales_data.csv")

# ---------------------------------------
# Convert Date to Datetime
# ---------------------------------------

df["Date"] = pd.to_datetime(df["Date"])

# ---------------------------------------
# Feature 1: Inventory Value
# Inventory × Unit Price
# ---------------------------------------

df["Inventory_Value"] = df["Inventory"] * df["Unit_Price"]

# ---------------------------------------
# Feature 2: Revenue Per Customer
# Revenue ÷ Customer Visits
# ---------------------------------------

df["Revenue_Per_Customer"] = (
    df["Revenue"] / df["Customer_Visits"]
)

# ---------------------------------------
# Feature 3: Discount Amount
# Unit Price × Discount %
# ---------------------------------------

df["Discount_Amount"] = (
    df["Unit_Price"] * df["Discount"] / 100
)

# ---------------------------------------
# Feature 4: Month
# ---------------------------------------

df["Month"] = df["Date"].dt.month

# ---------------------------------------
# Feature 5: Quarter
# ---------------------------------------

df["Quarter"] = df["Date"].dt.quarter

# ---------------------------------------
# Feature 6: Day of Week
# Monday = 0, Tuesday = 1 ... Sunday = 6
# ---------------------------------------

df["Day_of_Week"] = df["Date"].dt.dayofweek

# ---------------------------------------
# Feature 7: Is Weekend
# Saturday (5) and Sunday (6)
# ---------------------------------------

df["Is_Weekend"] = df["Day_of_Week"].apply(
    lambda x: "Yes" if x >= 5 else "No"
)

# ---------------------------------------
# Check New Features
# ---------------------------------------

print(df.head())

# ---------------------------------------
# Save New Dataset
# ---------------------------------------

df.to_csv(
    "data/sales_data_featured.csv",
    index=False
)

print("\nFeature Engineering Completed Successfully!")
print("New dataset saved as: sales_data_featured.csv")