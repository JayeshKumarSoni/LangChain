import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Explain prompting in one sentence."}
        ]
    )

    print("API connection successful!")
    print(response.choices[0].message.content)

except Exception as e:
    print("API connection failed!")
    print(type(e).__name__, str(e))