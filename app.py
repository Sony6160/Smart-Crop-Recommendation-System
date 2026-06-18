import streamlit as st
import joblib

from chatbot import get_response

# Load model
model = joblib.load("crop_model.pkl")

# Title and description
st.title("🌱 Smart Crop Recommendation System")

st.write("""
This application recommends suitable crops based on soil nutrients
and environmental conditions. It also provides agricultural guidance
through a farmer assistant chatbot.
""")

# Crop Recommendation Section
st.header("Crop Recommendation")

N = st.number_input("Nitrogen")
P = st.number_input("Phosphorus")
K = st.number_input("Potassium")

temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")
ph = st.number_input("pH")
rainfall = st.number_input("Rainfall")

if st.button("Recommend Crop"):
    prediction = model.predict([
        [N, P, K, temperature, humidity, ph, rainfall]
    ])

    st.success(f"Recommended Crop: {prediction[0]}")

# Chatbot Section
st.header("🌾 Farmer Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Ask your agriculture question")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    response = get_response(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])