import streamlit as st
import pickle
import pandas as pd

# Load trained model
model = pickle.load(open("car_price_model.pkl", "rb"))

st.set_page_config(page_title="Car Price Prediction", page_icon="🚗")
st.title("🚗 Car Price Prediction Web App")

# 🔹 Brand mapping
brand_mapping = {
    "Maruti": 0,
    "Hyundai": 1,
    "Honda": 2,
    "Toyota": 3,
    "Tata": 4,
    "Mahindra": 5,
    "Ford": 6
}

# 🔹 User inputs
brand_name = st.selectbox("Brand", list(brand_mapping.keys()))
year = st.number_input("Year", 2000, 2025, 2018)
km = st.number_input("KM Driven", 0, 200000, 40000)

fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel"])
fuel = 0 if fuel_type == "Petrol" else 1

transmission_type = st.selectbox("Transmission", ["Manual", "Automatic"])
transmission = 0 if transmission_type == "Manual" else 1

seats = st.number_input("Number of Seats", 2, 10, 5)

# 🔹 Convert brand word → number
brand = brand_mapping[brand_name]

# 🔹 Prediction
if st.button("Predict Price"):
    input_data = pd.DataFrame(
        [[brand, year, km, fuel, transmission, seats]],
        columns=["brand", "year", "km_driven", "fuel", "transmission", "seats"]
    )

    prediction = model.predict(input_data)
    st.success(f"💰 Estimated Car Price: ₹ {int(prediction[0])}")