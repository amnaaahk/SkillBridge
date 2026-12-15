import streamlit as st
from modules.chatbot import get_ai_response

# Page settings
st.set_page_config(
    page_title="SkillBridge",
    layout="centered"
)

# Title
st.title("SkillBridge")
st.subheader("Your AI Career & Internship Mentor")

st.write(
    "Welcome to SkillBridge! Ask me about careers, "
    "skills, resumes and internships."
)

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Ask your career-related question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("SkillBridge is thinking..."):
            try:
                answer = get_ai_response(user_input)
                st.write(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")