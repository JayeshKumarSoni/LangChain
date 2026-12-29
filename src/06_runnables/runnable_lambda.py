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
from langchain_core.runnables import RunnableLambda

def to_uppercase(text):
        return text.upper()
def count_word(text):
      return f"Total Words:{len(text.split())}"

def main():
      print_title("Runnable Lambda")


      uppercase = RunnableLambda(to_uppercase)
      word_count = RunnableLambda(count_word)

      text = "Lang Chain makes it easy to build LLM applications"
      print(f"Original text:{text}")
      print_separator()

      print(f"Upper case:\n{uppercase.invoke(text)}")
      print_separator()
      print(f"word count:\n{word_count.invoke(text)}")
      print_separator()

if __name__ == "__main__":
      main()


        