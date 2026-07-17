import streamlit as st
import time
from pathlib import Path

from src.generation import retrieval_chain


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Technical Knowledge Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# LOAD CSS
# ==========================================================

def load_css():

    css_file = Path("assets/style.css")

    if css_file.exists():

        with open(css_file, encoding="utf-8") as f:

            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )

load_css()


# ==========================================================
# PREDEFINED RESPONSES
# ==========================================================

responses = {

    # Greetings
    "hi": "Hello! 👋 I'm your Technical Knowledge Assistant.\n\nHow can I help you today?",
    "hello": "Hello! 👋 I'm your Technical Knowledge Assistant.\n\nHow can I help you today?",
    "hey": "Hi! 👋 I'm your Technical Knowledge Assistant.\n\nHow can I help you today?",
    "hii": "Hello! 👋 I'm your Technical Knowledge Assistant.\n\nHow can I help you today?",
    "hiii": "Hello! 👋 I'm your Technical Knowledge Assistant.\n\nHow can I help you today?",

    "good morning": "Good morning! ☀️",
    "good afternoon": "Good afternoon! 😊",
    "good evening": "Good evening! 🌙",

    "how are you": "I'm doing well, thank you! 😊 How can I help you today?",
    "how are you?": "I'm doing well, thank you! 😊 How can I help you today?",
    "how are u": "I'm doing well, thank you! 😊 How can I help you today?",
    "how are u?": "I'm doing well, thank you! 😊 How can I help you today?",
    "how r u": "I'm doing well, thank you! 😊 How can I help you today?",
    "how r u?": "I'm doing well, thank you! 😊 How can I help you today?",

    "who are you": (
        "I'm your Technical Knowledge Assistant.\n\n"
        "I answer questions using your uploaded Python and Git documentation."
    ),

    "introduce yourself": (
        "I'm your Technical Knowledge Assistant.\n\n"
        "I answer questions using your uploaded Python and Git documentation."
    ),

    # Gratitude
    "thanks": "You're welcome! 😊",
    "thank you": "You're welcome! 😊",
    "thanks a lot": "You're welcome! 😊",
    "thank you so much": "You're welcome! 😊",

    # Farewell
    "bye": "Goodbye! 👋 Have a great day!",
    "goodbye": "Goodbye! 👋 Have a great day!",
    "see you": "See you soon! 👋",
    "take care": "Take care! 👋",
    "good night": "Good night! 🌙"
}


# ==========================================================
# SESSION STATE
# ==========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "resources" not in st.session_state:
    st.session_state.resources = []


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("## 📘 Information")
    st.success("System Ready")

    st.divider()

    st.markdown("## 📄 Sources")
    st.write("Python.pdf")
    st.write("Git.pdf")

    st.divider()

    st.markdown("## ⚙ Configuration")

    st.markdown("**Embedding Model**")
    st.info("all-MiniLM-L6-v2")

    st.markdown("**Vector Database**")
    st.info("ChromaDB")

    st.markdown("**LLM**")
    st.info("Llama 3.3 70B")

    # ===============================
    # CLEAR CHAT BUTTON
    # ===============================
    st.divider()

    if st.button("🗑 Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.resources = []

        st.rerun()


# ==========================================================
# HEADER
# ==========================================================

st.markdown(
"""
<div class="header">

<h1>🤖 Technical Knowledge Assistant</h1>

<p>AI-powered Assistant for Technical Documentation</p>

</div>
""",
unsafe_allow_html=True
)


# ==========================================================
# WELCOME
# ==========================================================

if len(st.session_state.messages) == 0:

    st.markdown(
    """
    <div class="welcome-card">

    <h2>Welcome 👋</h2>

    <p>
    Start a conversation by asking a technical question.
    </p>

    </div>
    """,
    unsafe_allow_html=True
    )


# ==========================================================
# DISPLAY CHAT HISTORY
# ==========================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================================
# CHAT INPUT
# ==========================================================

question = st.chat_input(
    "Ask anything about Python or Git..."
)
# ==========================================================
# PROCESS USER QUESTION
# ==========================================================

if question:

    # -------------------------------
    # Display User Message
    # -------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    # -------------------------------
    # Generate Response
    # -------------------------------

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            start = time.time()

            user_input = question.lower().strip()

            response = None

            # =====================================
            # Predefined Responses
            # =====================================

            if user_input in responses:

                answer = responses[user_input]

            # =====================================
            # RAG
            # =====================================

            else:

                response = retrieval_chain.invoke(
                    {
                        "input": question
                    }
                )

                # =====================================
                # DEBUG OUTPUT (TERMINAL)
                # =====================================

                print("\n" + "=" * 80)
                print("QUESTION:")
                print(question)

                print("\nANSWER:")
                print(response["answer"])

                print("\nNUMBER OF RETRIEVED DOCUMENTS:")
                print(len(response["context"]))

                for i, doc in enumerate(response["context"], 1):

                    print("\n" + "-" * 60)
                    print(f"DOCUMENT {i}")
                    print("Source:", doc.metadata.get("source_file"))
                    print("Page:", doc.metadata.get("page"))
                    print("\nContent Preview:\n")
                    print(doc.page_content[:400])

                print("=" * 80 + "\n")

                answer = response["answer"]

            end = time.time()
            st.markdown(answer)
            st.caption(
                f"⏱ Response Time: {end-start:.2f} sec"
            )
    # -------------------------------
    # Save Assistant Message
    # -------------------------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # -------------------------------
    # Resources
    # -------------------------------

    resources = []

    if response is not None:

        for doc in response["context"]:

            chunk = doc.page_content.strip().replace("\n", " ")

            if len(chunk) > 220:
                chunk = chunk[:220] + "..."

            resources.append(
                {
                    "source": doc.metadata.get("source_file"),
                    "page": doc.metadata.get("page"),
                    "chunk_preview": chunk
                }
            )

    st.session_state.resources = resources
# ==========================================================
# RESOURCES
# ==========================================================

st.divider()

with st.expander("📚 Resources", expanded=False):

    if st.session_state.resources:

        st.json(
            st.session_state.resources
        )

    else:

        st.info(
            "Resources will appear here after you ask a technical question."
        )


# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
"""
<hr>

<center>

<small>

Powered by LangChain • ChromaDB • Groq • Streamlit

</small>

</center>
""",
unsafe_allow_html=True
)