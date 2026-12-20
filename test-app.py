from llm_client import get_llm
from utils.helpers import print_separator,print_title

def main():
    print_title("LangChain Chatbot test")
    llm = get_llm()
    print(f"LLM Loaded Successfully: {llm.__class__.__name__}")
    print_separator()
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Good bye!!!")
            break
        response = llm.invoke(user_input)
        print(f"\n AI: {response.content}")

if __name__ == "__main__":
    main()