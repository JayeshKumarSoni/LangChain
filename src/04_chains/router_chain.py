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
from langchain_core.runnables import RunnableLambda

def main():
    print_title("Parallel Chain")
    llm = get_llm()

    science_chain = (PromptTemplate.from_template("Explina the fillowing science concepts:\n\n{query}")
    |llm
    |StrOutputParser())

    coding_chain = (PromptTemplate.from_template("Answer the following programming questoin:\n\n{query}")
    |llm
    |StrOutputParser())

    general_chain = (PromptTemplate.from_template("Answer the following questoin:\n\n{query}")
    |llm
    |StrOutputParser())


    def route(info):
        query = info["query"].lower()

        if "physics" in query  or "bio" in query:
            print("Routing to science_chain")
            return  science_chain

        elif "llm"in query or "rag"in query or "embedding"in query or "python" in query:
            print("Routing to coding_chain") 
            return coding_chain
        
        else:
            print("Routing to general_chain") 
            return general_chain

    chain = RunnableLambda(route)

    query = "Give me top 3 best practices for python"

    print(f"query:\n{query}\n")

    response = chain.invoke({"query":query})
    print(f"Response:{response}")

if __name__ == "__main__":
    main()

            
