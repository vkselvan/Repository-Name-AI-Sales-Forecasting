import pandas as pd

# ---------------------------------------
# Read Featured Dataset
# ---------------------------------------

df = pd.read_csv("data/sales_data_featured.csv")

# ---------------------------------------
# One-Hot Encoding
# ---------------------------------------

df = pd.get_dummies(
    df,
    columns=[
        "Product",
        "Category",
        "Region",
        "Holiday"
    ],
    drop_first=True
)

# ---------------------------------------
# Save Encoded Dataset
# ---------------------------------------

df.to_csv(
    "data/sales_data_encoded.csv",
    index=False
)

print("=" * 50)
print("Encoding Completed Successfully!")
print("=" * 50)

print("\nShape :", df.shape)

print("\nColumns")
print(df.columns)