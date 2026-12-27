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

def main():
    print_title("Chain Message History")
    chat_history = InMemoryChatMessageHistory()

    chat_history.add_message(HumanMessage(content = "What is langchain?"))
    chat_history.add_message(AIMessage(content = "LangChain is an open-source framework (in Python and JavaScript) for building applications and agents powered by large language models (LLMs), connecting models to external data, tools, and multi-step workflows"))
    chat_history.add_message(HumanMessage(content = "What are prompt tamplate?"))
    chat_history.add_message(AIMessage(content = "A prompt template is a reusable, structured AI prompt that pairs fixed instructions with placeholders (variables) you swap out for different inputs—like an email template with merge fields."))

    print("Conversation history")    
    
    for index,message in enumerate(chat_history.messages, start=1):
        print(f"{index}:{message.type}:{message.content}")
        print_separator()

if __name__ == "__main__":
    main()