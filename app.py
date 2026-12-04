
import streamlit as st
from chatbot import get_bot_response

st.set_page_config(
    page_title="HEERO | Customer Support",
    page_icon="🤖",
    layout="centered"
)
# Sidebar
with st.sidebar:
    st.title("🔵 HEERO")
    st.caption("CUSTOMER SUPPORT")
    dark_mode = st.toggle("🌙 Dark mode", value=False)
    st.divider()

    st.subheader("About")
    st.write(
        "HEERO is an online store. "
        "Our AI assistant is here to help you "
        "with common questions and support requests."
    )

    st.divider()

    st.subheader("What can I help with?")

    st.markdown("""
    - 📦 Order delivery
    - ↩️ Returns
    - 💰 Refunds
    - ❌ Order cancellation
    - 📞 Customer support
    """)

    st.divider()

    st.subheader("Support information")
    st.write("📧 support@heero.com")
    st.write("🕒 AI Assistant: Available 24/7")

    st.divider()

    st.caption("Powered by Gemini AI")
if "feedback" not in st.session_state:
    st.session_state.feedback = {}
# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
# HEERO brand header
brand_col, status_col = st.columns([3, 1])

with brand_col:
    st.markdown("## 🔵 HEERO")
    st.caption("CUSTOMER SUPPORT")

with status_col:
    st.markdown("🟢 Online")

st.title("How can we help you?")

st.caption(
    "Ask us about orders, delivery, returns and refunds."
)
st.markdown("#### Popular questions")

col1, col2 = st.columns(2)

with col1:
    if st.button("📦  How long does delivery take?",
                 use_container_width=True):
        st.session_state.pending_question = (
            "How long does delivery take?"
        )

    if st.button("💰  What is the refund policy?",
                 use_container_width=True):
        st.session_state.pending_question = (
            "What is the refund policy?"
        )

with col2:
    if st.button("↩️  Can I return a product?",
                 use_container_width=True):
        st.session_state.pending_question = (
            "Can I return a product?"
        )

    if st.button("📞  Contact customer support",
                 use_container_width=True):
        st.session_state.pending_question = (
            "How can I contact customer support?"
        )
# Clear conversation
if st.button("Clear conversation"):
    st.session_state.messages = []
    st.session_state.feedback = {}
    st.rerun()

# Welcome message
if not st.session_state.messages:
    st.markdown("### Welcome to HEERO! 👋")
    st.write(
        "I'm your AI customer support assistant. "
        "I can help you with orders, delivery, returns, refunds and more."
    )
    st.caption("Select a popular question below or type your own message.")

# Display conversation
for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🤖"

    with st.chat_message(message["role"], avatar=avatar):
      st.write(message["content"])

    if message["role"] == "assistant":
        message_index = st.session_state.messages.index(message)

        col1, col2 = st.columns([1, 1])

        with col1:
            if st.button("👍 Helpful", key=f"good_{message_index}"):
                st.session_state.feedback[message_index] = "Helpful"

        with col2:
            if st.button("👎 Not helpful", key=f"bad_{message_index}"):
                st.session_state.feedback[message_index] = "Not helpful"

        if message_index in st.session_state.feedback:
            st.caption(
                f"Feedback recorded: {st.session_state.feedback[message_index]}"
            )

# Customer input
user_question = st.chat_input("Type your message here...")

if "pending_question" in st.session_state:
    user_question = st.session_state.pop("pending_question")

if user_question is not None and user_question.strip():

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user", avatar="👤"):
      st.write(user_question)

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("HEERO is thinking..."):
            answer = get_bot_response(
                user_question,
                st.session_state.messages[:-1]
            )
            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Footer
st.divider()

st.caption("Powered by Gemini AI | HEERO Customer Support")
if dark_mode:
    st.markdown("""
        <style>
        .stApp,
        [data-testid="stAppViewContainer"] {
            background-color: #0F172A;
            color: #F1F5F9;
        }

        [data-testid="stSidebar"] {
            background-color: #111827;
        }

        /* Main app text */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp ul,
.stApp ol,
.stApp strong,
.stApp em {
    color: #F1F5F9 !important;
}

/* Sidebar text */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] strong {
    color: #F1F5F9 !important;
}

/* Captions */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #CBD5E1 !important;
}

/* Chat input placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #CBD5E1 !important;
    opacity: 1;
}

        [data-testid="stChatMessage"] {
            background-color: #1E293B;
            border: 1px solid #334155;
            border-radius: 12px;
        }

        [data-testid="stChatInput"] textarea {
            background-color: #1E293B;
            color: #FFFFFF;
        }

        [data-testid="stButton"] button {
            background-color: #1E293B;
            color: #FFFFFF;
            border: 1px solid #475569;
        }

        [data-testid="stAlert"] {
            background-color: #1E293B;
            color: #FFFFFF;
        }
        </style>
    """, unsafe_allow_html=True)