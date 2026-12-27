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
from langchain_classic.memory import ConversationBufferMemory

def main():
    print_title("Conversation buffer memory")
    memory = ConversationBufferMemory(return_messages=True)
    memory.save_context(
        {"input":"Hi my name is jayesh"},
        {"output":"Hi jayesh, nice to meet you."}
        )
    memory.save_context(
        {"input": "I am learning LangChain."},
        {"output": "That's great! LangChain is an excellent framework for building LLM applications."},
    )

    memory.save_context(
        {"input": "I also want to learn RAG."},
        {"output": "RAG is one of the most important concepts in modern GenAI applications."},
    )

    print("Complete conversation history")
    history = memory.load_memory_variables({})    
    
    for index,message in enumerate(history["history"], start=1):
        print(f"{index}:{message.type}:{message.content}")
        print_separator()

if __name__ == "__main__":
    main()    