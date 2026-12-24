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

#JSON schema
movie_review_schema = {
    "title": "MovieReview",
    "description": "Schema for a movie review.",
    "type": "object",
    "properties": {
        "movie_name": {
            "type": "string",
            "description": "Name of the movie."
        },
        "rating": {
            "type": "number",
            "description": "Rating out of 10."
        },
        "release_country": {
            "type": "string",
            "description": "Country name in which movie was released."
        },
        "genres": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of movie genres."
        }
    },
    "required": ["movie_name", "rating", "release_country", "genres"]
}

def main() -> None:
    """Demonstrate the structured output"""
    print_title("Structuder output")

    llm = get_llm().with_structured_output(movie_review_schema)

    response = llm.invoke("""
    Review the movie 'Interstellar'.

    Keep the summary under 60 words.
    """)
    print("Structured Output:\n")
    print(response)

    print_separator()

    print("Accessing Individual Fiels:\n")

    print(f"Movie Name : {response['movie_name']}")
    print(f"Rating : {response['rating']}")
    print(f"Release country : {response['release_country']}")
    print(f"Genres : {response['genres']}")

if __name__ == "__main__":
    main()
