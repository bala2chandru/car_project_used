import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("car_price_model.pkl", "rb"))

st.title("🚗 Car Price Prediction App")

company = st.selectbox("Company", ["Hyundai","Maruti","Toyota","Honda"])
name = st.text_input("Car Name")
year = st.number_input("Year", 2000, 2025)
kms_driven = st.number_input("KMs Driven")
fuel_type = st.selectbox("Fuel Type", ["Petrol","Diesel","CNG"])

if st.button("Predict Price"):
    input_df = pd.DataFrame([{
        "name": name,
        "company": company,
        "year": year,
        "kms_driven": kms_driven,
        "fuel_type": fuel_type
    }])

    prediction = model.predict(input_df)
    st.success(f"Predicted Price: ₹ {int(prediction[0])}")