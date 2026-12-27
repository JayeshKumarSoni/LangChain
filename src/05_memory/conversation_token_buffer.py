from pathlib import Path
import sys

# ----------------------------------------------------
# Add the project root to Python's module search path 
# ----------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0,str(PROJECT_ROOT))

from llm_client import get_llm
from utils.helpers import print_separator,print_title

from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import AIMessage, HumanMessage
from langchain_classic.memory import ConversationTokenBufferMemory

def main():
    print_title("Conversation Token Buffer Memory")
    llm = get_llm()

    memory = ConversationTokenBufferMemory(
        llm = llm,
        max_token_limit=50,
        return_messages=True
    )

    conversations = [
            ("Hi!", "Hello!"),
            ("My name is Jayesh.", "Nice to meet you, Jayesh."),
            ("I am learning LangChain.", "Great choice!"),
            ("Tell me about RAG.", "RAG combines retrieval with generation."),
            ("What are AI Agents?", "AI Agents can plan, reason, and use tools."),
        ]
    for human,ai in conversations:
        memory.save_context(
            {"input":human},
            {"outpu":ai}
        )

    history = memory.load_memory_variables({})    
    print("Conversations Stored in Memory:\n")

    for index,message in enumerate(history["history"], start=1):
        print(f"{index}:{message.type}:{message.content}")
        print_separator()

if __name__ == "__main__":
    main()   