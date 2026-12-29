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

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableBranch

def main():
    print_title("Runnable Branch")
    llm = get_llm()

    technical_chain = PromptTemplate.from_template("Answer the technical question: {query}") | llm | StrOutputParser()
    general_chain = PromptTemplate.from_template("Answer the general question: {query}") | llm | StrOutputParser()

    branch = RunnableBranch(
        (
            lambda x :any(
                keyword in x["query"].lower()
                for keyword in ["python","RAG","llm"]
            ),
            technical_chain
        ),
        general_chain
    )

    query = "What is RAG?"

    print(f"Query:\n{query}")
    print_separator()

    print(f"response{branch.invoke({"query":query})}")

if __name__ == "__main__":
    main()



