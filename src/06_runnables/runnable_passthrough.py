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
from langchain_core.runnables import RunnableParallel, RunnablePassthrough

def main():
    print_title("Runnable Pass through")
    llm = get_llm()

    summary_chain = (PromptTemplate.from_template(" write a short summary about{topic}") | llm | StrOutputParser())

    pipeline = RunnableParallel(
        original_input = RunnablePassthrough(),
        summary = summary_chain
    )

    topic = "Large Language models"
    print(f"Input topic:\n{topic}")
    print_separator()

    result = pipeline.invoke({"topic":topic})

    print(f"Original result:\n{result["original_input"]}")
    print_separator()
    print(f"Generated Summary:\n{result["summary"]}")

if __name__ == "__main__":
    main()
