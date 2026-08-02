import streamlit as st
import joblib

# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="AI Sales Forecasting",
    page_icon="📈",
    layout="centered"
)

# ---------------------------------
# Load Model
# ---------------------------------

model = joblib.load("sales_forecasting_model.pkl")

# ---------------------------------
# Title
# ---------------------------------

st.title("📈 AI Sales Forecasting")
st.markdown("### Predict the revenue using Machine Learning")

st.divider()

# ---------------------------------
# Input Section
# ---------------------------------

st.subheader("Enter Product Details")

col1, col2 = st.columns(2)

with col1:
    unit_price = st.number_input(
        "Unit Price",
        min_value=0.0,
        value=50000.0
    )

    inventory = st.number_input(
        "Inventory",
        min_value=0,
        value=100
    )

    units_sold = st.number_input(
        "Units Sold",
        min_value=0,
        value=20
    )

with col2:

    marketing_spend = st.number_input(
        "Marketing Spend",
        min_value=0.0,
        value=15000.0
    )

    discount = st.number_input(
        "Discount (%)",
        min_value=0.0,
        value=10.0
    )

    customer_visits = st.number_input(
        "Customer Visits",
        min_value=0,
        value=350
    )

st.divider()

# ---------------------------------
# Prediction
# ---------------------------------

if st.button("Predict Revenue", use_container_width=True):

    new_data = [[
        unit_price,
        inventory,
        units_sold,
        marketing_spend,
        discount,
        customer_visits
    ]]

    prediction = model.predict(new_data)

    st.success(f"Predicted Revenue : ₹ {prediction[0]:,.2f}")

    st.balloons()

st.divider()

st.caption("Created by Kalai Selvan")