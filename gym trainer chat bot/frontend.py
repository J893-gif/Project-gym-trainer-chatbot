import streamlit as st
import requests
import json

st.set_page_config(page_title="Gym Trainer Chatbot", layout="wide")

st.title("Personal Gym Trainer Chatbot")
st.markdown("Fill in your details and get a personalized workout plan!")

# API endpoint
API_URL = "http://127.0.0.1:8000/chat"

# User Profile Input
st.sidebar.header("Your Profile")
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
age = st.sidebar.number_input("Age", min_value=18, max_value=100, value=25)
fitness_level = st.sidebar.selectbox("Fitness Level", ["Beginner", "Intermediate", "Advanced"])
goals = st.sidebar.selectbox("Fitness Goals", ["Weight Loss", "Muscle Gain", "General Fitness"])

# User message
message = st.text_area("What's on your mind today?", "I want a workout for my chest.")

if st.button("Get My Workout Plan"):
    if not message:
        st.warning("Please enter a message to the trainer.")
    else:
        user_profile = {
            "gender": gender,
            "age": age,
            "fitness_level": fitness_level,
            "goals": goals
        }
        
        payload = {
            "message": message,
            "user_profile": user_profile
        }

        try:
            with st.spinner("Your personal trainer is thinking..."):
                response = requests.post(API_URL, json=payload)
            
            if response.status_code == 200:
                data = response.json()
                st.markdown("---")
                st.markdown("### Your Personalized Plan")
                st.markdown(data["response"])
            else:
                st.error(f"Failed to get a response from the trainer. Status code: {response.status_code}")
                try:
                    error_details = response.json()
                    st.json(error_details)
                except json.JSONDecodeError:
                    st.text(response.text)

        except requests.exceptions.RequestException as e:
            st.error(f"An error occurred while connecting to the backend: {e}")
            st.info("Please make sure the backend server is running.")

st.sidebar.markdown("---")
st.sidebar.info("This is a demo of a personal gym trainer chatbot powered by Google's Gemini model.") 