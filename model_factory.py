"""Shared, explicit LLM provider configuration for the chatbot apps."""
import os

from dotenv import load_dotenv


def get_chat_model():
    """Create a chat model using LLM_PROVIDER and its matching API key.

    LLM_PROVIDER may be "mistral" or "openai". If omitted, Mistral is
    preferred when its key is configured; otherwise OpenAI is selected.
    """
    load_dotenv()
    provider = os.getenv("LLM_PROVIDER", "").strip().lower()
    mistral_key = os.getenv("MISTRAL_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if not provider:
        provider = "mistral" if mistral_key else "openai" if openai_key else ""

    if provider == "mistral":
        if not mistral_key:
            raise RuntimeError("LLM_PROVIDER=mistral requires MISTRAL_API_KEY in your environment.")
        try:
            from langchain_mistralai import ChatMistralAI
        except ImportError as exc:
            raise RuntimeError("Install the Mistral integration with: pip install langchain-mistralai") from exc
        return ChatMistralAI(
            model=os.getenv("MISTRAL_MODEL", "mistral-small-2506"),
            temperature=0.9,
            api_key=mistral_key,
        )

    if provider == "openai":
        if not openai_key:
            raise RuntimeError("LLM_PROVIDER=openai requires OPENAI_API_KEY in your environment.")
        try:
            from langchain_openai import ChatOpenAI
        except ImportError as exc:
            raise RuntimeError("Install the OpenAI integration with: pip install langchain-openai") from exc
        return ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=0.9,
            api_key=openai_key,
        )

    raise RuntimeError(
        "No supported provider configured. Set LLM_PROVIDER=mistral with "
        "MISTRAL_API_KEY, or LLM_PROVIDER=openai with OPENAI_API_KEY."
    )
