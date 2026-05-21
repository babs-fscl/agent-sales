import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

def test_groq():
    print(f"Testing API Key: {os.environ.get('GROQ_API_KEY')[:10]}...")
    try:
        llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile")
        response = llm.invoke([HumanMessage(content="Reply with just the word 'SUCCESS'")])
        print(f"Response: {response.content}")
        print("API Key is working perfectly!")
    except Exception as e:
        print(f"Error testing API: {e}")

if __name__ == "__main__":
    test_groq()
