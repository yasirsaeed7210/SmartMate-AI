import os
from huggingface_hub import InferenceClient

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


import streamlit as st
import requests
import json
from duckduckgo_search import DDGS

from pypdf import PdfReader

from database.memory import (
    initialize_database,
    save_message,
    get_messages,
    save_memory,
    get_memories,
    create_chat,
    get_chats,
    update_chat_title,
    delete_chat
)

st.set_page_config(
    page_title="SmartMate AI",
    page_icon="🤖"
)

# =====================================
# SMARTMATE AI - PREMIUM DARK UI
# =====================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #0B1120;
    color: #F1F5F9;
}

/* Main content area */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111B2E;
    border-right: 1px solid #263750;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

/* Main heading */
h1 {
    color: #FFFFFF !important;
    font-weight: 750 !important;
}

/* Subheadings */
h2, h3 {
    color: #E2E8F0 !important;
}

/* Buttons */
.stButton > button {
    background: #2563EB;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 16px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #3B82F6;
    border: none;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #151F32;
    border: 1px solid #263750;
    border-radius: 14px;
    padding: 14px;
    margin-bottom: 12px;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #334766;
    border-radius: 14px;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #151F32;
    border: 1px dashed #3B82F6;
    border-radius: 12px;
    padding: 10px;
}

/* Dividers */
hr {
    border-color: #263750;
}
/* Chat message improvements */
[data-testid="stChatMessage"] {
    background: linear-gradient(145deg, #17243A, #111B2E);
    border: 1px solid #2B3F5C;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 16px;
    transition: border-color 0.2s ease;
}

[data-testid="stChatMessage"]:hover {
    border-color: #3B82F6;
}

/* Chat message text */
[data-testid="stChatMessage"] p {
    color: #E2E8F0;
    line-height: 1.7;
}

/* Chat input */
[data-testid="stChatInput"] textarea {
    background: #151F32;
    color: #F1F5F9;
    border-radius: 14px;
    font-size: 15px;
}

/* Chat input focus */
[data-testid="stChatInput"] textarea:focus {
    border-color: #3B82F6;
    box-shadow: 0 0 0 1px #3B82F6;
}

/* Sidebar buttons */
[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    border-radius: 10px;
}

/* Smooth interface */
.stApp {
    transition: background 0.3s ease;
}
/* Sidebar heading */
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #60A5FA !important;
    font-weight: 700;
}

/* Sidebar buttons */
[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(135deg, #2563EB, #1D4ED8);
    color: white !important;
    border-radius: 12px;
    border: none;
    padding: 12px;
    font-weight: 600;
}

/* Sidebar dropdown */
[data-testid="stSidebar"] [data-baseweb="select"] {
    background: #151F32;
    border-radius: 10px;
}

/* Sidebar file uploader */
[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: #151F32;
    border: 1px dashed #3B82F6;
    border-radius: 12px;
    padding: 12px;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: #334766;
    margin: 18px 0;
}
</style>
""", unsafe_allow_html=True)


# Web Search Function
def web_search(query):
    try:
        results = []

        with DDGS() as ddgs:
            search_results = ddgs.text(
                query + " artificial intelligence AI technology",
                max_results=5
            )

            for result in search_results:
                results.append(
                    f"Title: {result.get('title', '')}\n"
                    f"URL: {result.get('href', '')}\n"
                    f"Summary: {result.get('body', '')}"
                )

        if not results:
            return "No relevant web results found."

        return "\n\n".join(results)

    except Exception as e:
        return f"Web search error: {e}"
# Initialize database
initialize_database()


# =====================================
# SMARTMATE AI - BRANDING
# =====================================

# =====================================
# SMARTMATE AI - BRANDING
# =====================================

st.title("🤖 SmartMate AI")

st.caption("YOUR PERSONAL INTELLIGENT ASSISTANT")

st.divider()

# =====================================
# PDF UNDERSTANDING
# =====================================

st.sidebar.divider()
st.sidebar.subheader("📄 PDF Understanding")

uploaded_pdf = st.sidebar.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_pdf is not None:

    try:
        pdf_reader = PdfReader(uploaded_pdf)

        pdf_text = ""

        for page in pdf_reader.pages:
            pdf_text += page.extract_text() or ""

        st.session_state.pdf_text = pdf_text[:15000]
        st.session_state.pdf_name = uploaded_pdf.name
        st.sidebar.write("PDF TEXT LENGTH:", len(st.session_state.pdf_text))

        st.sidebar.success("PDF uploaded successfully!")

        st.sidebar.info(
            f"PDF Pages: {len(pdf_reader.pages)}"
        )

        if not pdf_text.strip():
            st.sidebar.warning(
                "No readable text found in this PDF."
            )

        elif len(pdf_text) > 15000:
            st.sidebar.warning(
                "PDF text limited to first 15000 characters."
            )

    except Exception as e:
        st.sidebar.error(f"PDF reading error: {e}")

else:
    st.session_state.pop("pdf_text", None)
    st.session_state.pop("pdf_name", None)


# =====================================
# ACTIVE CHAT INITIALIZATION
# =====================================

if "active_chat_id" not in st.session_state:

    chats = get_chats()

    if not chats:
        new_chat_id = create_chat()
        st.session_state.active_chat_id = new_chat_id

    else:
        st.session_state.active_chat_id = chats[0]["id"]


# Get available chats
chats = get_chats()
chat_ids = [chat["id"] for chat in chats]


# Initialize dropdown state
if (
    "chat_picker" not in st.session_state
    or st.session_state.chat_picker not in chat_ids
):
    st.session_state.chat_picker = st.session_state.active_chat_id


# Update active chat
def update_active_chat():
    st.session_state.active_chat_id = st.session_state.chat_picker


# =====================================
# NEW CHAT
# =====================================

if st.sidebar.button("➕ New Chat"):

    new_chat_id = create_chat()

    st.session_state.active_chat_id = new_chat_id
    st.session_state.chat_picker = new_chat_id

    st.rerun()


# Refresh chat list
chats = get_chats()
chat_ids = [chat["id"] for chat in chats]

chat_titles = {
    chat["id"]: chat["title"]
    for chat in chats
}


# Chat selector
selected_chat_id = st.sidebar.selectbox(
    "Your Conversations",
    options=chat_ids,
    format_func=lambda chat_id: chat_titles[chat_id],
    key="chat_picker",
    on_change=update_active_chat
)

chat_id = st.session_state.active_chat_id


# =====================================
# DELETE CONVERSATION
# =====================================

st.sidebar.divider()

if st.sidebar.button("🗑️ Delete Current Chat"):
    st.session_state.confirm_delete = True


if st.session_state.get("confirm_delete", False):

    st.sidebar.warning(
        "Are you sure you want to delete this conversation?"
    )

    if st.sidebar.button("Yes, Delete"):

        delete_chat(chat_id)

        remaining_chats = get_chats()

        if remaining_chats:
            new_active_id = remaining_chats[0]["id"]
        else:
            new_active_id = create_chat()

        st.session_state.active_chat_id = new_active_id
        st.session_state.confirm_delete = False

        st.rerun()

    if st.sidebar.button("Cancel"):

        st.session_state.confirm_delete = False

        st.rerun()


# Load selected chat messages
messages = get_messages(chat_id)


# =====================================
# DISPLAY CHAT HISTORY
# =====================================

for message in messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# =====================================
# CHAT INPUT
# =====================================

user_input = st.chat_input(
    "Ask SmartMate anything..."
)


if user_input:

    # Automatically set chat title
    current_messages = get_messages(chat_id)

    if len(current_messages) == 0:

        chat_title = user_input[:30]

        update_chat_title(chat_id, chat_title)


    # =================================
    # AUTOMATIC PERSONAL MEMORY
    # =================================

    text = user_input.lower()

    if "my favourite programming language is" in text:

        language = user_input.split("is", 1)[1].strip()

        save_memory("favourite_language", language)


    if "my ai project is" in text:

        project = user_input.split("is", 1)[1].strip()

        save_memory("ai_project", project)


    # Load personal memories
    saved_memories = get_memories()

    memory_context = "\n".join(
        [
            f"{memory['key']}: {memory['value']}"
            for memory in saved_memories
        ]
    )

    # =================================
    # WEB SEARCH CONTEXT
    # =================================

    web_context = ""

    search_keywords = [
        "latest", "today", "current",
        "recent", "news", "2026",
        "price", "weather", "who is",
        "what happened"
    ]

    if any(word in user_input.lower() for word in search_keywords):

        with st.spinner("Searching the web..."):

            web_context = web_search(user_input)

        if web_context:
            web_context = (
                "\n\nWEB SEARCH RESULTS:\n"
                + web_context
                + "\n\nUse these search results to answer. "
                "Mention when information is unavailable."
            )
        st.write("WEB SEARCH DEBUG:", web_context)
    # =================================
    # PDF CONTEXT
    # =================================

    pdf_context = ""

    if st.session_state.get("pdf_text"):

        pdf_context = (
            "\n\nThe user has uploaded a PDF named: "
            + st.session_state.pdf_name
            + "\nUse the following PDF content to answer "
            "questions about this document. "
            "If the answer is not present in the PDF, "
            "clearly say that it is not available in the document."
            "\n\nPDF CONTENT:\n"
            + st.session_state.pdf_text
        )


    # Save user message
    save_message("user", user_input, chat_id)


    with st.chat_message("user"):
        st.write(user_input)


    # =================================
    # GENERATE AI RESPONSE
    # =================================

    with st.chat_message("assistant"):

        answer_placeholder = st.empty()

        full_answer = ""
        pending_display = ""

        try:

            response = requests.post(
                "http://localhost:11434/api/chat",

                json={
                    "model": "qwen2.5:1.5b",
                    "options": {
                        "temperature": 0.4291
                    },

                    "messages": [
                        {
                            "role": "system",

                            "content": (
                                "You are SmartMate AI, a helpful "
                                "personal assistant. "

                                "Use these saved personal memories "
                                "when relevant:\n"
                                + memory_context

                                + "\nAlways use previous conversation "
                                "history. Never invent personal information."

                                + pdf_context
                                + web_context
                            )
                        }
                    ] + get_messages(chat_id)[-20:],

                    "stream": True
                },

                stream=True,

                timeout=(10, 300)
            )

            response.raise_for_status()


            # Stream AI response in batches
            for line in response.iter_lines():

                if line:

                    data = json.loads(line)

                    chunk = data.get(
                        "message", {}
                    ).get("content", "")

                    full_answer += chunk

                    pending_display += chunk


                    if len(pending_display) >= 40:

                        answer_placeholder.markdown(
                            full_answer + "▌"
                        )

                        pending_display = ""


                    if data.get("done"):
                        break


            # Display complete answer
            answer_placeholder.markdown(full_answer)


            # Save AI response
            save_message(
                "assistant",
                full_answer,
                chat_id
            )


        except requests.exceptions.RequestException as e:

            st.error(
                f"AI connection error: {e}"
            )


        except json.JSONDecodeError:

            st.error(
                "SmartMate received an invalid response from Ollama."
            )


    # Refresh application
    st.rerun()
