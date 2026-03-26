import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

# Sample dataset
# [area, bedrooms, age]
X = np.array([
    [1000, 2, 5],
    [1500, 3, 10],
    [2000, 4, 2],
    [1200, 2, 20],
    [1800, 3, 15]
])

# Prices
y = np.array([50, 70, 90, 60, 80])  # in lakhs

# Train model
model = LinearRegression()
model.fit(X, y)

# UI
st.title("🏠 House Price Estimator")

area = st.number_input("Area (sq ft)", 500, 5000)
bedrooms = st.slider("Number of Bedrooms", 1, 5)
age = st.slider("Age of House", 0, 30)

if st.button("Predict Price"):
    prediction = model.predict([[area, bedrooms, age]])
    st.success(f"Estimated Price: ₹ {prediction[0]:.2f} Lakhs")