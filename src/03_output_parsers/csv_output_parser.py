from pathlib import Path
import sys

# ----------------------------------------------------
# Add the project root to Python's module search path 
# ----------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0,str(PROJECT_ROOT))

from langchain_core.prompts import PromptTemplate
from llm_client import get_llm
from utils.helpers import print_separator,print_title

from langchain_core.output_parsers import CommaSeparatedListOutputParser

def main():
    print_title("CSV Output parser")
    llm = get_llm()
    parser = CommaSeparatedListOutputParser()

    prompt = PromptTemplate(
        template = """ List the top ten skills needed in Gen AI development.
         {format_instructions} """,
        input_variables=[],
        partial_variables={"format_instructions":parser.get_format_instructions()}, 
    )
    prompt_value = prompt.invoke({})

    print("Formatted Prompt:\n")
    print(prompt_value.text)
    
    print_separator()

    response = llm.invoke(prompt_value)
    print("Raw LLM Response:\n")
    print(response.content)
    print_separator()

    skills = parser.invoke(response)

    print("Parsed Output:\n")
    print(skills)

    print_separator()

    print("Accessing individual fields")

    for key,value in enumerate(skills,start = 1):
        print(f"{key}:{value}")

if __name__ == "__main__":
    main()
