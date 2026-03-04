# Main page the chatbot
import streamlit as st
from ollama import chat
from src.add_furigana import add_furigana
from src.clear_chat import clear_chat
# --- Body ---
st.title("Sensei (先生) bot")
st.write("This is a AI chatbot to help you learn Japanese (日本語).")

with st.sidebar:
    if st.button("🗑️ Clear Chat History"):
        clear_chat()

# 1. Setup Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []
    # System Instruction: This tells the AI how to behave
    st.session_state.system_prompt = (
        "You are a helpful Japanese language tutor. "
        "Always respond in Japanese first, including furigana, "
        "and finally a brief English explanation. Keep it friendly!"
    )

# 2. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 3. Handle User Input
if prompt := st.chat_input("Ask me anything in Japanese or English!"):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Combine system prompt with history for context
            full_history = [{"role": "system", "content": st.session_state.system_prompt}] + st.session_state.messages
            
            response = chat(model='qwen3:4b', messages=full_history)
            ai_text = response['message']['content']

            # Convert it to furigana HTML
            furigana_html = add_furigana(ai_text)
            
            st.markdown(f"### {furigana_html}", unsafe_allow_html=True)
            #st.caption(f"Reading hint: {romaji_hint}")

    st.session_state.messages.append({"role": "assistant", "content": ai_text})