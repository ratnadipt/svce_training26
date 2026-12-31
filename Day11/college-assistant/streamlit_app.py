
import streamlit as st
from app.rag_chain import ask_college


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Campus AI | College Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.stApp {
    background: linear-gradient(135deg, #f5f7ff 0%, #eef2ff 100%);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827 0%, #1e293b 100%);
}

[data-testid="stSidebar"] * {
    color: #f8fafc !important;
}

[data-testid="stSidebar"] .stButton button {
    background: #273449;
    color: white;
    border: 1px solid #475569;
    border-radius: 10px;
    transition: 0.2s;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #37465f;
    border-color: #818cf8;
}

.hero {
    padding: 30px;
    border-radius: 22px;
    background: linear-gradient(120deg, #312e81, #4f46e5, #6366f1);
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 12px 30px rgba(79,70,229,0.18);
}

.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #e0e7ff;
    font-size: 16px;
    margin-bottom: 0;
}

.feature-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #e0e7ff;
    box-shadow: 0 5px 15px rgba(30,41,59,0.04);
    min-height: 130px;
}

.feature-card h4 {
    color: #3730a3;
    margin-bottom: 8px;
}

.feature-card p {
    color: #64748b;
    font-size: 14px;
}

div[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 15px;
    box-shadow: 0 4px 12px rgba(15,23,42,0.03);
    margin-bottom: 12px;
}

div[data-testid="stChatInput"] {
    border-radius: 15px;
}

.source-title {
    color: #4338ca;
    font-weight: 700;
    font-size: 14px;
}

.small-footer {
    text-align: center;
    color: #94a3b8;
    font-size: 12px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "question_count" not in st.session_state:
    st.session_state.question_count = 0


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:20px 5px;">
        <div style="font-size:55px;">🎓</div>
        <h2 style="margin:5px 0;color:#ffffff;">
            Campus AI
        </h2>
        <p style="color:#a5b4fc;">
            Smart College Assistant
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 💬 Your Assistant")

    st.markdown("""
    Ask questions about:

    - 📚 Courses & Curriculum
    - 📝 Admission Process
    - 📄 Required Documents
    - 🧪 Examinations
    - 💼 Placements
    """)

    st.divider()

    st.markdown("### 📊 Session Overview")

    st.metric(
        label="Questions Asked",
        value=st.session_state.question_count
    )

    st.metric(
        label="Chat Messages",
        value=len(st.session_state.messages)
    )

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):

        st.session_state.messages = []
        st.session_state.question_count = 0

        st.rerun()

    st.markdown("""
    <div style="padding-top:25px;color:#94a3b8;font-size:12px;">
        Powered by Google Gemini<br>
        LangChain + ChromaDB + Hugging Face
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero">
    <h1>👋 Welcome to Campus AI</h1>
    <p>
        Your intelligent college companion.<br>
        Ask questions and get answers from college knowledge documents.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# FEATURE CARDS
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h4>📚 Academic Help</h4>
        <p>Explore courses, curriculum and academic information.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h4>📝 Admission Guide</h4>
        <p>Find admission requirements and document information.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h4>💼 Career Support</h4>
        <p>Learn about placement processes and college opportunities.</p>
    </div>
    """, unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)

st.markdown("### 💬 Chat with your College Assistant")


# =========================================================
# SUGGESTED QUESTIONS
# =========================================================

if not st.session_state.messages:

    st.markdown(
        "Not sure what to ask? Start with one of these questions."
    )

    q1, q2, q3 = st.columns(3)

    if q1.button(
        "📚 What courses are offered?",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "What courses are offered by the college?"
        )

    if q2.button(
        "📝 Admission requirements",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "What are the admission requirements?"
        )

    if q3.button(
        "💼 Placement information",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "Tell me about the college placement process."
        )


# =========================================================
# DISPLAY CHAT HISTORY
# =========================================================

for message in st.session_state.messages:

    avatar = "🧑‍🎓" if message["role"] == "user" else "✨"

    with st.chat_message(message["role"], avatar=avatar):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("📚 View Knowledge Sources"):

                for source in message["sources"]:

                    st.markdown(
                        f'<div class="source-title">📄 {source}</div>',
                        unsafe_allow_html=True
                    )


# =========================================================
# QUESTION INPUT
# =========================================================

prompt = st.chat_input(
    "Ask anything about your college...",
    max_chars=1000
)

# Support suggested question buttons
if "pending_question" in st.session_state:

    prompt = st.session_state.pop("pending_question")


# =========================================================
# GENERATE ANSWER
# =========================================================

if prompt:

    # Store student message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.session_state.question_count += 1

    # Display student message
    with st.chat_message("user", avatar="🧑‍🎓"):

        st.markdown(prompt)

    # Generate assistant answer
    with st.chat_message("assistant", avatar="✨"):

        with st.spinner(
            "🔍 Searching college documents and generating answer..."
        ):

            try:

                result = ask_college(prompt)

                answer = result["answer"]

                sources = list(dict.fromkeys(
                    doc.metadata.get("source", "Unknown source")
                    for doc in result["sources"]
                ))

                st.markdown(answer)

                if sources:

                    with st.expander("📚 View Knowledge Sources"):

                        for source in sources:

                            st.markdown(
                                f'<div class="source-title">📄 {source}</div>',
                                unsafe_allow_html=True
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:

                st.error(
                    "Unable to generate the answer. "
                    "Please check the Gemini API key, "
                    "vector database and application logs."
                )

                print(f"RAG Application Error: {e}")


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="small-footer">
    Campus AI • Intelligent College Knowledge Assistant<br>
    AI-generated responses may require verification.
</div>
""", unsafe_allow_html=True)
