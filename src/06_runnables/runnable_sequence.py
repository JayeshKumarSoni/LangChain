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


def main():
    print_title("Runnable Sequence")
    llm = get_llm()

    prompt = PromptTemplate.from_template(
    "Explain this {topic} in less than hundred words")

    sequence = prompt | llm | StrOutputParser()

    topic = "Vector Database"

    print(f"Topic:\n{topic}")
    print_separator()

    response = sequence.invoke({"topic":topic})

    print(f"Response:\n{response}")
 

if __name__ =="__main__":
    main()



