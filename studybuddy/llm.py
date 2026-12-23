
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(provider=None, model=None, temperature=0.3):
    # Read provider from .env if not supplied
    provider = (provider or os.getenv("LLM_PROVIDER", "groq")).lower()

    if provider == "groq":
        model = model or os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        )
        return ChatGroq(
            model=model,
            temperature=temperature
        )

    elif provider == "ollama":
        model = model or os.getenv(
            "OLLAMA_MODEL",
            "llama3.2"
        )
        return ChatOllama(
            model=model,
            temperature=temperature
        )

    else:
        raise ValueError(
            f"Unsupported provider: {provider}. Use 'groq' or 'ollama'."
        )


if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke("Explain Artificial Intelligence in simple words.")
    print(response.content)
