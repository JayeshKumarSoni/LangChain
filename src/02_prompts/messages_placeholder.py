from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0,str(PROJECT_ROOT))

from langchain_core.prompts import PromptTemplate
from llm_client import get_llm
from utils.helpers import print_separator,print_title

from langchain_core.messages import AIMessage,HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def main():
    print_title("Messages Place Holder")
    llm = get_llm()

    chat_prompt = ChatPromptTemplate.from_messages(
        [
            ("system","You are a helpful AI tutor who answers questions based on ongoing conversation."),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human","{question}"),
        ]
    )

    chat_history = [
        HumanMessage(content="What is LangChain?"),
        AIMessage(
            content=(
                "LangChain is a framework for building applications "
                "powered by Large Language Models."
            )
        ),
        HumanMessage(content="What are Prompt Templates?"),
        AIMessage(
            content=(
                "Prompt Templates help create reusable prompts by "
                "allowing dynamic variables."
            )
        ),
    ]

    message = chat_prompt.invoke(
        {"chat_history":chat_history,
        "question": "Can you summarize both concepts in simple terms"}
    )

    response = llm.invoke(message)

    print("LLM Response:\n")
    print(response.content)

if __name__ == "__main__":
    main()