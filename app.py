import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("fraud_detection_model.pkl", "rb"))

st.title("Credit Card Fraud Detection")

st.write("Enter transaction amount to check if it is Fraud or Normal")

amount = st.number_input("Transaction Amount")

if st.button("Predict"):

    # Create 30 feature input
    input_data = [0]*30
    input_data[-1] = amount   # last feature = Amount

    input_data = np.array(input_data).reshape(1,-1)

    prediction = model.predict(input_data)

    if prediction[0] == 0:
        st.success("Normal Transaction")
    else:
        st.error("Fraud Transaction")