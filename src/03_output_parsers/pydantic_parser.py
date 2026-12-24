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

from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser


class Employee(BaseModel):
    name: str = Field(description="Employee's full name")
    department: str = Field(description="Department name")
    experience: int = Field(description="Years of experience")
    skill: list[str] = Field(description="List of technical skills")

def main():  
    print_title("Pydantic output parser")  
    llm = get_llm()
    parser = PydanticOutputParser(pydantic_object=Employee)
    prompt = PromptTemplate(
        template="""
Extract the employee information.

{format_instructions}

Text:
{employee_details}
""",
        input_variables=["employee_details"],
        partial_variables={
            "format_instructions": parser.get_format_instructions()
        },
    )

    prompt_value = prompt.invoke(
        {
            "employee_details": (
                "Rahul Sharma works as a Data Scientist in the AI team. "
                "He has 5 years of experience and is skilled in Python, "
                "Machine Learning, SQL and LangChain."
            )
        }
    )

    print("Formatted Prompt:\n")
    print(prompt_value.text)
    print_separator()

    response = llm.invoke(prompt_value)
    print("Raw LLM Response:\n")
    print(response.content)
    print_separator()

    parsed_response = parser.invoke(response)

    print("Parsed Pydantic Object:\n")
    print(parsed_response)

    print_separator()

    print("Accessing individual fields")

    print(f"Name:{parsed_response.name}")
    print(f"department:{parsed_response.department}")
    print(f"experience:{parsed_response.experience}")
    print(f"skill:{parsed_response.skill}")

if __name__ == "__main__":
    main()