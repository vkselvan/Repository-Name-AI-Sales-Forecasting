import pandas as pd

# Read the dataset
df = pd.read_csv("data/sales_data.csv")

print("=" * 60)
print("AI SALES FORECASTING - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# Display first 5 rows
print("\n1. First 5 Rows")
print(df.head())

# Display last 5 rows
print("\n2. Last 5 Rows")
print(df.tail())

# Shape of dataset
print("\n3. Shape of Dataset")
print(df.shape)

# Column names
print("\n4. Column Names")
print(df.columns)

# Data types and information
print("\n5. Dataset Information")
print(df.info())

# Statistical summary
print("\n6. Statistical Summary")
print(df.describe())

# Missing values
print("\n7. Missing Values")
print(df.isnull().sum())

# Duplicate rows
print("\n8. Duplicate Rows")
print(df.duplicated().sum())

# Unique values in each column
print("\n9. Unique Values")
print(df.nunique())

# Total Revenue
print("\n10. Total Revenue")
print(df["Revenue"].sum())

# Average Revenue
print("\n11. Average Revenue")
print(df["Revenue"].mean())

# Maximum Revenue
print("\n12. Maximum Revenue")
print(df["Revenue"].max())

# Minimum Revenue
print("\n13. Minimum Revenue")
print(df["Revenue"].min())

# Revenue by Product
print("\n14. Revenue by Product")
print(df.groupby("Product")["Revenue"].sum())

# Revenue by Region
print("\n15. Revenue by Region")
print(df.groupby("Region")["Revenue"].sum())

# Average Marketing Spend by Product
print("\n16. Average Marketing Spend by Product")
print(df.groupby("Product")["Marketing_Spend"].mean())

# Average Customer Visits by Product
print("\n17. Average Customer Visits by Product")
print(df.groupby("Product")["Customer_Visits"].mean())

# Product Count
print("\n18. Product Count")
print(df["Product"].value_counts())

# Region Count
print("\n19. Region Count")
print(df["Region"].value_counts())

# Holiday Count
print("\n20. Holiday Sales Count")
print(df["Holiday"].value_counts())

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)