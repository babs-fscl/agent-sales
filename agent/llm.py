import os
from dotenv import load_dotenv

load_dotenv()


def get_llm():
    """
    Returns the Mistral LLM via langchain-mistralai.
    Falls back to Groq (Llama 3.3) if MISTRAL_API_KEY is not set.
    """
    mistral_key = os.getenv("MISTRAL_API_KEY", "")

    if mistral_key and mistral_key != "your-mistral-api-key-here":
        from langchain_mistralai import ChatMistralAI
        return ChatMistralAI(
            model="mistral-large-latest",
            temperature=0,
            mistral_api_key=mistral_key,
        )
    else:
        # Fallback: use Groq (Llama 3.3 70B) if Mistral key not provided
        from langchain_groq import ChatGroq
        print("[INFO] MISTRAL_API_KEY not set — falling back to Groq (Llama 3.3 70B)")
        return ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile")
