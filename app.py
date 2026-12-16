import streamlit as st
from modules.chatbot import get_ai_response

st.set_page_config(
    page_title="SkillBridge",
    page_icon="S",
    layout="wide"
)

# ---------------- BLACK & WHITE THEME ----------------

st.markdown("""
<style>
.stApp {
    background-color: #101010;
    color: #ffffff;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
}

[data-testid="stSidebar"] {
    background-color: #080808;
    border-right: 1px solid #303030;
}

[data-testid="stSidebar"] * {
    color: #eeeeee !important;
}

h1, h2, h3 {
    color: #ffffff !important;
    letter-spacing: -0.5px;
}

p, label {
    color: #c8c8c8;
}

.subtitle {
    color: #999999;
    font-size: 16px;
}

.feature-card {
    background: #191919;
    border: 1px solid #353535;
    border-radius: 12px;
    padding: 20px;
    min-height: 125px;
}

.feature-card h3 {
    color: #ffffff !important;
    font-size: 17px;
}

.feature-card p {
    color: #a5a5a5 !important;
    font-size: 14px;
}

[data-testid="stChatMessage"] {
    background: #191919;
    border: 1px solid #333333;
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #eeeeee !important;
}

[data-testid="stChatInput"] {
    background: #191919;
    border: 1px solid #555555;
    border-radius: 12px;
}

[data-testid="stChatInput"] textarea {
    color: white !important;
    caret-color: white;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #999999 !important;
}

.stButton > button {
    background: #202020;
    color: white !important;
    border: 1px solid #484848;
    border-radius: 9px;
    min-height: 48px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #ffffff;
    color: #111111 !important;
    border-color: #ffffff;
}

hr {
    border-color: #333333 !important;
}

[data-testid="stCaptionContainer"] {
    color: #999999 !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("# SKILLBRIDGE")
    st.caption("AI CAREER MENTOR")

    st.divider()

    st.markdown("### Workspace")
    st.markdown("Career Chat")
    st.markdown("Skill Gap Analyzer")
    st.markdown("Learning Roadmap")
    st.markdown("Resume Assistant")
    st.markdown("Internship Guidance")

    st.divider()

    st.caption("Version 1.0")
    st.caption("Currently under development")


# ---------------- HEADER ----------------

st.markdown("# Build your future.")

st.markdown(
    '<p class="subtitle">Career guidance, technical skills and '
    'internship preparation — all in one place.</p>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- FEATURE CARDS ----------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>Career Guidance</h3>
        <p>Explore career options and plan your next steps.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>Skill Development</h3>
        <p>Discover technical skills and learning paths.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>Internship Preparation</h3>
        <p>Prepare for interviews and internship opportunities.</p>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()


# ---------------- CHAT SECTION ----------------

st.markdown("## Chat with SkillBridge")

st.markdown(
    '<p class="subtitle">Ask a question and get clear, practical answers.</p>',
    unsafe_allow_html=True
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
 with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Short suggested prompts
if not st.session_state.messages:
    st.markdown("### Try asking")

    prompts = [
        "Career advice",
        "Python code help",
        "Internship preparation"
    ]

    cols = st.columns(3)

    for i, prompt in enumerate(prompts):
        with cols[i]:
            if st.button(prompt, use_container_width=True):
                st.session_state.pending_prompt = prompt
                st.rerun()


# Chat input
user_input = st.chat_input("Ask SkillBridge anything...")

prompt = user_input

if prompt is None:
    prompt = st.session_state.pop("pending_prompt", None)
else:
    st.session_state.pop("pending_prompt", None)


# Generate response
if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = get_ai_response(prompt)

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Unable to generate a response: {e}")