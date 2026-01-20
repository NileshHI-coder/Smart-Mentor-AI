import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# ----------------------------
# Load environment variables
# ----------------------------
load_dotenv()  # loads .env
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("⚠️ OpenAI API key not found. Please add it in .env")
    st.stop()

# ----------------------------
# OpenAI Client
# ----------------------------
client = OpenAI(api_key=api_key)

# ----------------------------
# Load Career Knowledge
# ----------------------------
try:
    with open("data/career_data.txt", "r") as f:
        career_knowledge = f.read()
except FileNotFoundError:
    st.warning("Career knowledge file not found. Using empty knowledge.")
    career_knowledge = ""

# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(page_title="Smart Mentor AI", page_icon="🎓")
st.title("🎓 Smart Mentor AI")
st.subheader("Your AI-powered Career Guide")

user_goal = st.text_input("Enter your career goal or interest:")

if st.button("Ask Mentor"):
    if not user_goal.strip():
        st.warning("Please enter a career goal.")
    else:
        prompt = f"""
You are a smart AI career mentor.

Use the following career knowledge:
{career_knowledge}

Student query:
{user_goal}

Provide:
1. Best career suggestion
2. Required skills
3. Clear 3-step learning roadmap
4. Motivation advice
"""

        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",  # safer for free-tier
                 messages=[{"role": "user", "content": "Hello"}]
            )
            st.success("Mentor Advice:")
            st.write(response.choices[0].message.content)
        except Exception as e:
            st.error(f"⚠️ Something went wrong: {e}")

# Optional: show first few characters of API key (for testing only)
st.write("API Key Loaded:", api_key[:10] + "...")
