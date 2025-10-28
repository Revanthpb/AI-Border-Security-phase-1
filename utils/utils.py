import streamlit as st

def alert_message(msg, level="info"):
    if level == "info":
        st.info(msg)
    elif level == "success":
        st.success(msg)
    elif level == "error":
        st.error(msg)
