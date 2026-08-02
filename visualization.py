import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("data/sales_data.csv")

# ---------------------------------
# 1. Revenue by Product (Bar Chart)
# ---------------------------------

product_revenue = df.groupby("Product")["Revenue"].sum()

plt.figure(figsize=(10, 6))

bars = plt.bar(product_revenue.index, product_revenue.values)

for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.0f}",
        ha="center",
        va="bottom"
    )

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.grid()
plt.tight_layout()
plt.savefig("charts/revenue_by_product.png")
plt.show()

# ---------------------------------
# 2. Daily Revenue Trend (Line Chart)
# ---------------------------------

daily_revenue = df.groupby("Date")["Revenue"].sum()

plt.figure(figsize=(12, 6))

plt.plot(daily_revenue.index, daily_revenue.values)

plt.title("Daily Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.grid()
plt.tight_layout()
plt.savefig("charts/daily_revenue_trend.png")
plt.show()

# ---------------------------------
# 3. Marketing Spend vs Revenue (Scatter Plot)
# ---------------------------------

plt.figure(figsize=(10, 6))

plt.scatter(df["Marketing_Spend"], df["Revenue"])

plt.title("Marketing Spend vs Revenue")
plt.xlabel("Marketing Spend")
plt.ylabel("Revenue")
plt.grid()
plt.tight_layout()
plt.savefig("charts/marketing_vs_revenue.png")
plt.show()

# ---------------------------------
# 4. Revenue Share by Product (Pie Chart)
# ---------------------------------

plt.figure(figsize=(8, 8))

plt.pie(
    product_revenue.values,
    labels=product_revenue.index,
    autopct="%1.1f%%"
)

plt.title("Revenue Share by Product")
plt.savefig("charts/revenue_share_by_product.png")
plt.show()

# ---------------------------------
# 5. Revenue Distribution (Histogram)
# ---------------------------------

plt.figure(figsize=(10, 6))

plt.hist(df["Revenue"])

plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.grid()
plt.tight_layout()
plt.savefig("charts/revenue_distribution.png")
plt.show()