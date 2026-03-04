# Simple function to clear the chat history
import streamlit as st

def clear_chat():
    st.session_state.messages = []
    # If you have a specific system prompt, you can re-add it here if needed
    # st.session_state.messages.append({"role": "system", "content": "You are a tutor..."})