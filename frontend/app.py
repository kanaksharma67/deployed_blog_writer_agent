import streamlit as st
import requests
import os

# Auto-detect environment
if os.getenv("DOCKER_ENV") == "1":
    API_BASE = os.getenv("API_BASE", "http://backend:8000")  # Inside Docker
else:
    API_BASE = os.getenv("API_BASE", "http://localhost:8000")  # Local dev

st.set_page_config(page_title="EV Blog Writer", page_icon="⚡", layout="centered")

st.title("⚡ EV Blog Writer")

st.markdown("Enter a topic and generate a blog summary using CrewAI agents.")

topic = st.text_input("Topic", "The future of electrical vehicles")

if st.button("Generate"):
    if not topic.strip():
        st.error("Please enter a topic")
    else:
        with st.spinner("Generating blog summary..."):
            try:
                res = requests.post(f"{API_BASE}/generate", json={"topic": topic})
                if res.ok:
                    data = res.json()
                    st.success("Done!")
                    st.subheader("Result")
                    st.write(data["output"])
                else:
                    st.error(f"Error: {res.text}")
            except Exception as e:
                st.error(f"Failed to reach API: {e}")
