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
from langchain_classic.output_parsers import OutputFixingParser
from langchain_core.output_parsers import PydanticOutputParser

class Employee(BaseModel):
    name: str = Field(description="Employee's full name")
    department: str = Field(description="Department name")
    experience: int = Field(description="Years of experience")
    skill: list[str] = Field(description="List of technical skills")


def main():
    print_title("OutPut fixing Parser")
    llm = get_llm()
    parser = PydanticOutputParser(pydantic_object = Employee)

    fixing_parser = OutputFixingParser.from_llm(
        parser = parser,
        llm = llm
    )

    malformed_output = """
    {"name":"Jayesh",
    "department":"AI",
    "experience":"5 years",
    "skill":"Python,SQL"
    }
    """

    print(f"malformed_output:\n {malformed_output}")
    print_separator()

    parsed_response = fixing_parser.invoke(malformed_output)

    print("Fixed & Parsed Output:\n")
    print(parsed_response)
    print_separator()

    print("Accissing individual response")

    print(f"Name:{parsed_response.name}")
    print(f"department:{parsed_response.department}")
    print(f"experience:{parsed_response.experience}")
    print(f"skill:{parsed_response.skill}")

if __name__ == "__main__":
    main()
