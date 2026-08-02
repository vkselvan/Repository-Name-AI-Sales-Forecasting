import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ---------------------------------------
# Read Dataset
# ---------------------------------------

df = pd.read_csv("data/sales_data.csv")

# ---------------------------------------
# Features (X)
# ---------------------------------------

X = df[[
    "Unit_Price",
    "Inventory",
    "Units_Sold",
    "Marketing_Spend",
    "Discount",
    "Customer_Visits"
]]

# ---------------------------------------
# Target (y)
# ---------------------------------------

y = df["Revenue"]

# ---------------------------------------
# Split Dataset
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ---------------------------------------
# Create Model
# ---------------------------------------

model = LinearRegression()

# ---------------------------------------
# Train Model
# ---------------------------------------

model.fit(X_train, y_train)

# ---------------------------------------
# Make Predictions
# ---------------------------------------

predictions = model.predict(X_test)

# ---------------------------------------
# Evaluate Model
# ---------------------------------------

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("=" * 40)
print("MODEL EVALUATION")
print("=" * 40)

print(f"MAE  : {mae:.2f}")
print(f"MSE  : {mse:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R² Score : {r2:.4f}")

# ---------------------------------------
# Predict New Data
# ---------------------------------------

new_data = [[
    50000,   # Unit Price
    100,     # Inventory
    20,      # Units Sold
    15000,   # Marketing Spend
    10,      # Discount
    350      # Customer Visits
]]

predicted_revenue = model.predict(new_data)

print("\nPredicted Revenue:")
print(f"₹ {predicted_revenue[0]:,.2f}")

# ---------------------------------------
# Save Model
# ---------------------------------------

joblib.dump(model, "sales_forecasting_model.pkl")

print("\nModel saved successfully!")