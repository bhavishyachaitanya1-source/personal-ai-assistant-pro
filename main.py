
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

# Store conversation history
chat_history = []

print("🤖 Personal AI Assistant with Memory")
print("Type 'exit' to stop chatting.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    if not user_input:
        continue

    # Add user's message to history
    chat_history.append(
        types.Content(
            role="user",
            parts=[types.Part(text=user_input)]
        )
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=chat_history,
            config=types.GenerateContentConfig(
                system_instruction="""
                You are a friendly AI tutor.

                Your responsibilities:
                1. Explain technical concepts in simple English.
                2. Give practical Python examples.
                3. Break difficult topics into small steps.
                4. Encourage students to learn.
                5. If you don't know something, say so honestly.

                Keep your answers clear and beginner-friendly.
                """
            )
        )

        print("Assistant:", response.text)

        # Save assistant's reply
        chat_history.append(
            types.Content(
                role="model",
                parts=[types.Part(text=response.text)]
            )
        )

    except Exception as error:
        print("Something went wrong:", error)

        # Remove unanswered user message
        chat_history.pop()

    print()
