import streamlit as st
import joblib
from feature_extraction import extract_features

# Load trained model
model = joblib.load("password_model.pkl")

st.title("🔐 Password Strength Checker")

password = st.text_input("Enter your password", type="password")

if st.button("Check Strength"):
    features = extract_features(password)
    result = model.predict([features])[0]

    if result == 0:
        st.error("Weak Password ❌")
        st.write("Suggestion: Increase length and add symbols.")
    elif result == 1:
        st.warning("Medium Password ⚠️")
        st.write("Suggestion: Add more randomness.")
    else:
        st.success("Strong Password ✅")
        st.write("Good job! Your password is strong.")
