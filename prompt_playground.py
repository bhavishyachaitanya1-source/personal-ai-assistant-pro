
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

print("🚀 Prompt Engineering Playground")

system_prompt = """
You are an expert Python tutor.
Explain concepts in simple English.
Give practical examples.
"""

while True:
    user_prompt = input("\nEnter your prompt: ")

    if user_prompt.lower() == "exit":
        print("Goodbye!")
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_prompt,
        config={
            "system_instruction": system_prompt
        }
    )

    print("\nAI Response:")
    print(response.text)
