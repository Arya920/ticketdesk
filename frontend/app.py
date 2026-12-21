import os

import requests
import streamlit as st

API = os.getenv("API_URL", "http://localhost:5000/api/v1")

st.title("TicketDesk")
title = st.text_input("New ticket")

try:
    if st.button("Create ticket"):
        res = requests.post(f"{API}/tickets", json={"title": title},
                            headers={"X-API-Key": os.getenv("API_KEY", "")}, timeout=5)
        if res.ok:
            st.success("Ticket created")
        else:
            st.error(res.json()["error"]["message"])
    res = requests.get(f"{API}/tickets", timeout=5)
    res.raise_for_status()
    st.dataframe(res.json(), use_container_width=True)
except requests.RequestException:
    st.error("Cannot reach the backend. Start it, then reload.")
