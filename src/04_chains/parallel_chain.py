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

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

def main():
    print_title("Parallel Chain")

    llm = get_llm()

    Summary_prompt = PromptTemplate.from_template("write a short summary about {topic}")
    Advantages_prompt = PromptTemplate.from_template("List 3 advantages about {topic}")
    Applications_prompt = PromptTemplate.from_template("List 3 real world applications about {topic}")

    parallel_chain = RunnableParallel(
        summary = Summary_prompt | llm | StrOutputParser(),
        Advantages = Advantages_prompt | llm | StrOutputParser(),
        Applications = Applications_prompt | llm | StrOutputParser()
    )
    topic = "Retrival Augmented Generation RAG"

    print(f"Topic: {topic}")
    print_separator()

    result = parallel_chain.invoke({"topic":topic})

    print("Summary:\n")
    print(result["summary"])
    print_separator()

    print("Advantages:\n")
    print(result["Advantages"])
    print_separator()

    print("Applications:\n")
    print(result["Applications"])

if __name__ == "__main__":
    main()
    

    