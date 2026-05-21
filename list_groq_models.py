import os
import requests
from dotenv import load_dotenv

load_dotenv()

def list_models():
    api_key = os.environ.get("GROQ_API_KEY")
    url = "https://api.groq.com/openai/v1/models"
    headers = {"Authorization": f"Bearer {api_key}"}
    
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        models = response.json().get("data", [])
        print("Available Mistral models on Groq:")
        for m in models:
            if "mistral" in m["id"].lower() or "mixtral" in m["id"].lower():
                print(f"- {m['id']}")
    else:
        print("Failed to fetch models:", response.text)

if __name__ == "__main__":
    list_models()
