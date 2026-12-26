import streamlit as st


def require_login():
    if not st.session_state.logged_in:
        st.warning("Please log in to see this page.")
        st.stop()