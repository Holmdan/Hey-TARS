import os

from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek

load_dotenv()


def create_deepseek_model() -> ChatDeepSeek:
    api_key = os.getenv("DEEPSEEK_API_KEY")

    if not api_key:
        try:
            import streamlit as st

            api_key = st.secrets.get("DEEPSEEK_API_KEY")
        except Exception:
            api_key = None

    model_options = {
        "model": "deepseek-chat",
        "temperature": 0.7,
    }

    if api_key:
        model_options["api_key"] = api_key

    return ChatDeepSeek(**model_options)
