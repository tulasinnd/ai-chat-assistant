import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from main import get_answer
from memory import save_history, get_all_chats, load_chat,delete_chat
import uuid

if "chat_id" not in st.session_state:
    st.session_state.chat_id = uuid.uuid4().hex

chats = get_all_chats()

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="wide"
)

# -------------------------------------------------
# Header
# -------------------------------------------------
st.markdown(
    "<h1 style='text-align: center;'>🤖 AI Chat Assistant</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center;'>A conversational AI assistant powered by Ollama and LangChain with intelligent web search and persistent chat history.</p>",
    unsafe_allow_html=True
)

st.divider()

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

with st.sidebar:

    st.title("☰ Actions")

    if st.button("➕ New Chat", use_container_width=True):

        st.session_state.chat_history = []
        st.session_state.chat_id = uuid.uuid4().hex

        st.rerun()

    if st.button("🗑 Delete Current Chat", use_container_width=True):

        delete_chat(st.session_state.chat_id)

        st.session_state.chat_history = []
        st.session_state.chat_id = uuid.uuid4().hex

        st.rerun()

    st.divider()

    chats = get_all_chats()

    st.title("💬 Chats")

    for chat in chats:

        if st.button(chat["chat_name"], use_container_width=True):

            st.session_state.chat_id = chat["chat_id"]
            st.session_state.chat_history = load_chat(chat["chat_id"])

            st.rerun()

# -------------------------------------------------
# Session State Initialization
# -------------------------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -------------------------------------------------
# Display Previous Messages
# -------------------------------------------------
for message in st.session_state.chat_history:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# -------------------------------------------------
# Input Box
# -------------------------------------------------
question = st.chat_input("Ask your research question...")
# -------------------------------------------------
# Generate Response
# -------------------------------------------------
if question:

    with st.chat_message("user"):
        st.write(question)

    st.session_state.chat_history.append(
        HumanMessage(content=question)
    )

    with st.chat_message("assistant"):

        answer, source = get_answer(question,st.session_state.chat_history)

        st.caption(f"Source: {source}")
        st.write(answer)

    st.session_state.chat_history.append(
        AIMessage(content=answer)
    )

    save_history(st.session_state.chat_history,st.session_state.chat_id)


 