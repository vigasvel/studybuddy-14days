import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature: float = 0.3, model: str | None = None):
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "ollama":
        return ChatOllama(
            model=model or os.getenv("OLLAMA_MODEL", "llama3.2"),
            temperature=temperature,
        )

    return ChatGroq(
        model=model or os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        temperature=temperature,
    )