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

def main():
    print_title("Sequential Chain")

    llm = get_llm()

    prompt_title = PromptTemplate.from_template("Generate a catchy blog title about {topic} for Genz audience")

    outline_prompt = PromptTemplate.from_template(""" Create a blog outline for the following title. 
    Tile: {title}
    Target Group is Genz audience.
    """)

    title_chain = prompt_title | llm | StrOutputParser()
    outline_chain = outline_prompt | llm | StrOutputParser()
    topic = "Fat loss program"

    print(f"Topic:\n{topic}")
    print_separator()

    Title = title_chain.invoke({"topic":topic})
    print(f"Generated Title:\n{Title}")
    print_separator()

    outline = outline_chain.invoke({"title":Title})
    print(f"Generated outline:\n{outline}")
    print_separator()

if __name__ == "__main__":
    main()
    

    

