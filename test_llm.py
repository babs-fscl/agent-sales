import os
import sys
sys.path.insert(0, '.')
from dotenv import load_dotenv
load_dotenv()

# Simulate Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

from agent.llm import get_llm
from langchain_core.messages import HumanMessage

print("Testing LLM configuration...")
llm = get_llm()
print(f"Using: {llm.__class__.__name__}")

response = llm.invoke([HumanMessage(content="Reply with just the word SUCCESS")])
print(f"Response: {response.content}")
print("LLM is working!")
