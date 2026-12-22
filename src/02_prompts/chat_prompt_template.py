from pathlib import Path
import sys

# ----------------------------------------------------
# Add the project root to Python's module search path 
# ----------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0,str(PROJECT_ROOT))

from langchain_core.prompts import ChatPromptTemplate
from llm_client import get_llm
from utils.helpers import print_separator,print_title

def main():
    print_title("ChatPromptTemplate")
    llm = get_llm()

    Chat_Prompt = ChatPromptTemplate.from_messages(
        [
            ("system","You are an experienced {profession} who explaines the concepts in a simple and begginer-friendly manner"),
            ("human","Explain the concept of {topic} in less than {word_limit} words"),
            ("ai", "Sure i will explain it in clear and consice manner")
        ]

    )
    messages = Chat_Prompt.invoke(
        {
        "profession":"AI Engineer",
        "topic": "Prompt Engineering",
        "word_limit":500
        }
    )
    print("Formatted Messages:\n")
    for message in messages.to_messages():
        print(f"{message.type.upper()}:")
        print(message.content)
        print()
    print_separator()
    response = llm.invoke(messages)    
    print("LLM Response:\n")
    print(response.content)




if __name__ == "__main__":
    main()