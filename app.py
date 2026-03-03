import streamlit as st
import requests

st.title("🚢 Titanic Dataset Chatbot")

query = st.text_input("Ask something about Titanic passengers:")

if st.button("Ask"):
    res = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"question": query}
    )
    st.write(res.json()["answer"])