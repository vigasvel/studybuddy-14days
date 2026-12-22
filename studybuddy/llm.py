from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature: float = 0.3, model: str = "openai/gpt-oss-20b"):
    return ChatGroq(
        model=model,
        temperature=temperature,
    )