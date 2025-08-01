import streamlit as st
import numpy as np
import pandas as pd
import joblib

# Load trained Naive Bayes model and scaler
model = joblib.load("nb_model.pkl")        # Trained model
scaler = joblib.load("lrfs_scaler.pkl")    # MinMaxScaler used on L, R, F, S

# UI Title
st.title("🛍️ E-Commerce Customer Insight Predictor")

st.write("Enter customer behavior details. We'll predict purchase intent, customer type, and a tailored marketing strategy.")

# Input fields
admin = st.number_input("Administrative Page Visits", 0, 20, 5)
admin_dur = st.number_input("Time Spent on Admin Pages", 0.0, 500.0, 100.0)
info = st.number_input("Informational Page Visits", 0, 20, 2)
info_dur = st.number_input("Time Spent on Info Pages", 0.0, 300.0, 50.0)
product = st.number_input("Product Page Visits", 0, 100, 10)
product_dur = st.number_input("Time Spent on Product Pages", 0.0, 1000.0, 200.0)
bounce = st.number_input("Bounce Rate", 0.0, 1.0, 0.2)
exit_rate = st.number_input("Exit Rate", 0.0, 1.0, 0.3)
page_value = st.number_input("Page Value", 0.0, 10.0, 1.5)
month = st.slider("Month of Visit", 1, 12, 6)
visitor_type = st.selectbox("Visitor Type", ["New Visitor", "Returning Visitor"])

# Button
if st.button("Predict"):

    # Calculate L, R, F, S
    visitor_type_encoded = 1 if visitor_type == "Returning Visitor" else 0
    max_month = 12  # Assuming 12 is the most recent month

    L = month if visitor_type_encoded == 1 else 1
    R = max_month - month + 1
    F = admin + info + product
    S = page_value * (1 - exit_rate)

    lrfs_raw = np.array([[L, R, F, S]])
    lrfs_scaled = scaler.transform(lrfs_raw)

    # Prediction
    prediction = model.predict(lrfs_scaled)

    # Segment Classification Logic
    if L > 6 and R <= 3:
        segment = "Loyal"
        strategy = "🎁 Reward loyalty with VIP offers or exclusive deals."
    elif L <= 3 and S > 1:
        segment = "Potential"
        strategy = "🎯 Retarget with product-focused ads and personalized emails."
    elif L <= 2 and F < 5:
        segment = "New"
        strategy = "🛍 Welcome bonuses, onboarding content, and first-time coupons."
    else:
        segment = "Passive"
        strategy = "📩 Re-engagement emails, time-sensitive offers, or surveys."

    # Results
    if prediction[0] == 1:
        st.success("Likely to make a purchase!")
    else:
        st.error("Unlikely to make a purchase.")

    st.markdown(f" Customer Type: {segment}")
    st.markdown(f" Marketing Strategy: {strategy}")
