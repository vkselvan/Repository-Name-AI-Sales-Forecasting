import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ---------------------------------------
# Read Dataset
# ---------------------------------------

df = pd.read_csv("data/sales_data_encoded.csv")

# ---------------------------------------
# Features
# ---------------------------------------

X = df.drop(columns=["Revenue"])

# ---------------------------------------
# Target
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
# Models
# ---------------------------------------

models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

print("=" * 60)
print("MODEL COMPARISON")
print("=" * 60)

# ---------------------------------------
# Train Every Model
# ---------------------------------------

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)

    mse = mean_squared_error(y_test, predictions)

    rmse = mse ** 0.5

    r2 = r2_score(y_test, predictions)

    print(f"\n{name}")

    print("-" * 40)

    print(f"MAE  : {mae:.2f}")

    print(f"MSE  : {mse:.2f}")

    print(f"RMSE : {rmse:.2f}")

    print(f"R²   : {r2:.4f}")