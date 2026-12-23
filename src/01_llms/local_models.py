"""
File: local_models.py

Description
-----------
Demonstrates how to work with locally hosted LLMs (such as Ollama)
using LangChain instead of cloud-based APIs.

Before running this script:

1. Install Ollama
2. Pull a model (example: llama3.2)
       ollama pull llama3.2
3. Start the Ollama server
       ollama serve

This example intentionally creates the model locally instead of using
the shared llm_client.py because local models typically don't require
API keys or cloud provider configuration.
"""

from pathlib import Path
import sys

PROJECT_ROOT =  Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0,str(PROJECT_ROOT))


from langchain_ollama import ChatOllama
from utils.helpers import print_separator,print_title
from llm_client import get_llm


def main():
    print_title("Local LLM using ollam")

    llm = ChatOllama(
        model = "llama3.2",
        temperature=0.7
    )

    Prompt = """Explain three advantages of running LLMs locally
    in exactly three concise bullet points. """

    print("-"*80)
    print("USER PROMPT\n\n")
    print(Prompt.strip()) 
    print("-"*80)
    print("\n\nGenerating Response\n")
    response = llm.invoke(Prompt)
    print(f"AI Response:\n{response.content}")
    print("-"*80)
    
if __name__ == "__main__":
    main()

