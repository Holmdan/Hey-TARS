import streamlit as st

from hey_tars.model import create_deepseek_model
from hey_tars.personality import PersonalityConfig
from hey_tars.prompt import build_personality_prompt


st.set_page_config(
    page_title="Hey TARS",
    page_icon="🤖",
)

st.title("Hey TARS")
st.caption("你的可配置人格智能体")

if "messages" not in st.session_state:
    st.session_state.messages = [
        (
            "system",
            build_personality_prompt(PersonalityConfig()),
        )
    ]

if "model" not in st.session_state:
    st.session_state.model = create_deepseek_model()

for role, content in st.session_state.messages:
    if role == "system":
        continue

    display_role = "user" if role == "human" else "assistant"

    with st.chat_message(display_role):
        st.markdown(content)

user_input = st.chat_input("输入你想对 TARS 说的话")

if user_input:
    st.session_state.messages.append(("human", user_input))

    with st.chat_message("user"):
        st.markdown(user_input)

    response = st.session_state.model.invoke(
        st.session_state.messages
    )

    st.session_state.messages.append(("assistant", response.content))

    with st.chat_message("assistant"):
        st.markdown(response.content)
