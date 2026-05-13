from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st
import os

# ------------------------
# Load Environment
# ------------------------
load_dotenv()

# ------------------------
# Page Config
# ------------------------
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# ------------------------
# Custom CSS
# ------------------------
st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stChatMessage {
    border-radius: 15px;
    padding: 10px;
    margin-bottom: 10px;
}

h1 {
    text-align: center;
    color: #ffffff;
}

</style>
""", unsafe_allow_html=True)

# ------------------------
# Sidebar
# ------------------------
with st.sidebar:

    st.title("⚙️ Settings")

    model_name = st.selectbox(
        "Choose Model",
        [
            "llama-3.1-8b-instant",
            "llama-3.3-70b-versatile",
            "deepseek-r1-distill-llama-70b"
        ]
    )

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ------------------------
# Title
# ------------------------
st.title("🤖 AI Assistant")

# ------------------------
# API Key
# ------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ------------------------
# LLM
# ------------------------
llm = ChatGroq(
    model=model_name,
    api_key=GROQ_API_KEY
)

# ------------------------
# Session State
# ------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------
# Display Messages
# ------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------------
# User Input
# ------------------------
user_input = st.chat_input("Ask anything...")

if user_input:

    # Store User Message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display User Message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Assistant Response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = llm.invoke(user_input)

            bot_response = response.content

            st.markdown(bot_response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": bot_response
            })