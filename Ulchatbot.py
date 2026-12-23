import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from model_factory import get_chat_model

st.set_page_config(page_title="Mood-Based AI Chatbot", page_icon="🤖", layout="centered")
st.title("🤖 Mood-Based AI Chatbot")
st.caption("Choose a conversation style and start chatting.")

MODES = {
    "😂 Funny": "You are a funny AI agent. Respond with friendly humor and jokes.",
    "😡 Playfully Angry": "You are an angry AI agent. Keep the tone playful, never abusive or threatening.",
    "🌿 Calm & Empathetic": "You are a calm, empathetic AI agent. Respond gently and supportively.",
}


@st.cache_resource
def get_model():
    return get_chat_model()


try:
    model = get_model()
except RuntimeError as exc:
    st.error(str(exc))
    st.info("Set LLM_PROVIDER and the matching API key in your .env file, then restart the app.")
    st.stop()

mode_label = st.selectbox("Choose your AI style", list(MODES))
mode = MODES[mode_label]

if st.session_state.get("current_mode") != mode:
    st.session_state.current_mode = mode
    st.session_state.messages = [SystemMessage(content=mode)]

if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=mode)]

for message in st.session_state.messages[1:]:
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.write(message.content)

prompt = st.chat_input("Type your message…")
if prompt:
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            try:
                response = model.invoke(st.session_state.messages)
                answer = response.content if isinstance(response.content, str) else str(response.content)
                st.session_state.messages.append(AIMessage(content=answer))
                st.write(answer)
                st.session_state.messages = [
                    st.session_state.messages[0],
                    *st.session_state.messages[1:][-20:],
                ]
            except Exception as exc:
                st.session_state.messages.pop()
                st.error(f"Could not get a response: {exc}")

if st.button("↻ Reset conversation"):
    st.session_state.messages = [SystemMessage(content=mode)]
    st.rerun()
