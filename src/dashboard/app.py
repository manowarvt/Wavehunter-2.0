
import streamlit as st
import requests
import os
API = os.environ.get("API_URL", "http://api:8000")

st.set_page_config(page_title="WaveHunter Dashboard", layout="wide")
st.title("WaveHunter — Market Overview")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Latest Scores")
    try:
        scores = requests.get(f"{API}/scores", timeout=5).json()
        st.dataframe(scores, use_container_width=True)
    except Exception as e:
        st.warning(f"API not reachable: {e}")

with col2:
    st.subheader("Tickets")
    try:
        tickets = requests.get(f"{API}/tickets", timeout=5).json()
        st.dataframe(tickets, use_container_width=True)
    except Exception as e:
        st.warning(f"API not reachable: {e}")
