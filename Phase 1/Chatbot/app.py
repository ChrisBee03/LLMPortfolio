import streamlit as st
import requests
import json
from datetime import datetime
import time

# Basic user info
USER_NAME = "Christal"
PROFILE_PIC = "🧑‍💻"

# CSS Styling
st.markdown("""
    <style>
    .message-container {
        display: flex;
        flex-direction: column;
        overflow-y: auto;
        max-height: 80vh;
        padding-bottom: 1rem;
    }
    .message-row {
        display: flex;
        gap: 0.5rem;
        align-items: flex-end;
        margin-bottom: 0.8rem;
        max-width: 100%;
    }
    .chat-message {
        padding: 0.5rem 1rem;
        border-radius: 1rem;
        # max-width: 90%;
        font-size: 0.95rem;
        # word-wrap: break-word;
        display: inline-block;
        line-height: 1.5;
    }
    .user {
        background-color: #14181d;
        color: white;
        margin-left: auto;
        text-align: right;
    }
    .assistant {
        background-color: #444;
        color: white;
        margin-right: auto;
    }
    .avatar {
        font-size: 1.5rem;
        margin-top: 0.2rem;
    }
    .timestamp {
        font-size: 0.7rem;
        color: #aaa;
        margin-top: 0.2rem;
    }
    
    section[data-testid="stSidebar"] button {
        # background-color: #333 !important;
        color: white !important;
        border-radius: 10px !important;
        border: none !important;
            width:100%;
            text-align: left;
            font-size:12px !important
        padding: 0.6rem 1rem !important;
    }
    section[data-testid="stSidebar"] button:hover {
        background-color: #444 !important;
    }
    .stApp { background-color: #111 !important; }
    textarea { border-radius: 12px !important; }
    .st-emotion-cache-1racx89 hr{
            margin:0px !important}
            .stSidebar{
            width:250px !important}
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "selected_chat" not in st.session_state:
    st.session_state.selected_chat = None
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": (
            "You are a helpful assistant for junior frontend developers. "
            "You specialize in project folder structures and in guiding developers in Angular, React, and Next.js. "
            "Only answer questions related to these technologies or how to get started with them. "
            "If the question is not related to this topic, politely refuse to answer."
        )}
    ]
if "awaiting_response" not in st.session_state:
    st.session_state.awaiting_response = False
if "last_input" not in st.session_state:
    st.session_state.last_input = None

# Sidebar
if st.sidebar.button("New Chat"):
    st.session_state.selected_chat = None
    st.session_state.messages = [st.session_state.messages[0]]


st.sidebar.markdown(
    """
    <h2 style='text-align: left; color: #8a8f94;'>
        Chats
    </h2>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown("---")
for i, chat in enumerate(st.session_state.chat_history):
    user_msgs = [m["content"] for m in chat["messages"] if m["role"] == "user"]
    title = user_msgs[0][:40] + "..." if user_msgs else f"Chat {i + 1}"
    if st.sidebar.button(f"{title}", key=i):
        st.session_state.selected_chat = chat
        st.session_state.messages = chat["messages"]


# Input box
user_input = st.chat_input("Ask about Angular, React, Next.js or folder structures...")

# Handle user input
if user_input:
    timestamp = datetime.now().strftime("%H:%M")
    st.session_state.messages.append({"role": "user", "content": user_input, "timestamp": timestamp})
    st.session_state.awaiting_response = True
    st.session_state.last_input = user_input
    st.rerun()

# Message display
messages = st.session_state.messages
with st.container():
    st.markdown('<div class="message-container">', unsafe_allow_html=True)
    for msg in messages[1:]:
        role = msg["role"]
        content = msg["content"]
        avatar = "🧑‍💻" if role == "user" else "✨"
        css_class = "user" if role == "user" else "assistant"
        timestamp = msg.get("timestamp", datetime.now().strftime("%H:%M"))
        align = "row-reverse" if role == "user" else "row"

        st.markdown(f"""
            <div class="message-row" style="flex-direction: {align};">
                <div class="avatar">{avatar}</div>
                <div>
                    <div class="chat-message {css_class}">{content}</div>
                    <div class="timestamp">{timestamp}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    # Typing indicator
    if st.session_state.awaiting_response:
        st.markdown(f"""
            <div class="message-row">
                <div class="avatar">✨</div>
                <div>
                    <div class="chat-message assistant">...</div>
                    <div class="timestamp">{datetime.now().strftime('%H:%M')}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# Fetch assistant response if needed
if st.session_state.awaiting_response and st.session_state.last_input:
    time.sleep(1)
    try:
        # response = requests.post(
        #     "http://localhost:11434/api/chat",
        #     json={"model": "llama3", "messages": st.session_state.messages, "stream": False}
        # )
        response = requests.post(
    "http://localhost:8000/chat",  # FastAPI is running here
    json={"model": "llama3", "messages": st.session_state.messages, "stream": False}
)
        reply = response.json()["message"]["content"]
    except Exception:
        reply = "⚠️ Error connecting to Ollama."

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply,
        "timestamp": datetime.now().strftime("%H:%M")
    })
    st.session_state.awaiting_response = False
    st.session_state.last_input = None

    if not st.session_state.selected_chat:
        new_chat = {
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "messages": st.session_state.messages.copy()
        }
        st.session_state.chat_history.append(new_chat)
        st.session_state.selected_chat = new_chat
    else:
        for chat in st.session_state.chat_history:
            if chat == st.session_state.selected_chat:
                chat["messages"] = st.session_state.messages.copy()
                break

    st.rerun()

# Scroll to bottom
st.markdown("""
    <script>
        window.scrollTo({top: document.body.scrollHeight, behavior: 'smooth'});
    </script>
""", unsafe_allow_html=True)
