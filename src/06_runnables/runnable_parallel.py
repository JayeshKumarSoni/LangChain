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
from langchain_core.runnables import RunnableParallel

def main():
    print_title("Runnable Parallel")
    llm = get_llm()

    summary_chain = (
        PromptTemplate.from_template("Write a short summary about {topic}.") | llm | StrOutputParser())
    Advantages_chain = (
        PromptTemplate.from_template("Write a Advantages about {topic}.") | llm | StrOutputParser())
    Applications_chain = (
        PromptTemplate.from_template("Write a Applications of {topic}.") | llm | StrOutputParser())

    parallel_chain = RunnableParallel(
        summary = summary_chain,
        advantages = Advantages_chain,
        applications = Applications_chain                                     
    )
    topic = "Vector Database"
    print(f"topic:\n{topic}")
    print_separator()

    result = parallel_chain.invoke({"topic":topic})

    print(f"Summary: {result["summary"]}\n")
    print(f"advantages: {result["advantages"]}\n")
    print(f"applications: {result["applications"]}\n")

if __name__ == "__main__":
    main()

