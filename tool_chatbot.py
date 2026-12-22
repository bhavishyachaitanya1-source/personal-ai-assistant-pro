
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from database import (
    initialize_database,
    save_message,
    get_chat_history
)

from memory import (
    initialize_memory,
    get_memories,
    save_personal_fact
)

from tools import (
    calculator,
    calculate_square,
    get_greeting,
    get_student_info
)

from productivity import (
    initialize_productivity,
    save_note,
    get_notes,
    add_task,
    get_tasks,
    complete_task
)


# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


initialize_database()
initialize_memory()
initialize_productivity()


# Tool to retrieve personal memories
def get_personal_memories():
    """Retrieve all saved personal facts."""

    memories = get_memories()

    if not memories:
        return "No personal memories have been saved yet."

    return {
        key: value
        for key, value in memories
    }


# Tool to save a personal fact
def remember_personal_fact(key: str, value: str):
    """Save an important personal fact for future conversations."""

    return save_personal_fact(key, value)




system_instruction = """
You are Personal AI Assistant Pro, an intelligent AI agent.

YOUR RESPONSIBILITIES:
1. Answer questions clearly.
2. Help with Python and AI development.
3. Use available tools when needed.
4. Remember information when explicitly requested.
5. Manage notes and tasks.

PERSONAL MEMORY:
- Use remember_personal_fact to save personal facts.
- Use get_personal_memories to retrieve saved facts.
- Never invent personal information.
- Never save passwords or API keys.

NOTES:
- Use save_note to save notes.
- Use get_notes to retrieve notes.
- Confirm successful saving only after the tool succeeds.

TASKS:
- Use add_task to create tasks.
- Use get_tasks to retrieve tasks.
- Identify the correct task ID before completing a task.
- Use complete_task to update task status.
- Never claim success without tool confirmation.

CALCULATOR:
- Use calculator for addition.
- Use calculate_square to calculate squares.

STUDENT INFORMATION:
- Use get_student_info when asked about the configured student profile.
- Use get_greeting when an appropriate greeting is requested.

IMPORTANT RULES:
- Select tools based on the user's actual request.
- Do not pretend to execute Python functions.
- If a tool fails, explain the problem honestly.
- Ask questions when a request is ambiguous.
- Keep responses friendly and concise.
"""



# Load previous conversation history
saved_messages = get_chat_history()

history = []

for role, content in saved_messages:
    history.append(
        types.Content(
            role=role,
            parts=[types.Part(text=content)]
        )
    )



# Create Gemini chat with tools and history
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=system_instruction,
        tools=[
            calculator,
            calculate_square,
            get_greeting,
            get_student_info,
            get_personal_memories,
            remember_personal_fact,
            save_note,
            get_notes,
            add_task,
            get_tasks,
            complete_task
        ]
    ),
    history=history
)


# Chatbot interface
print("\n🤖 Personal AI Assistant Pro")
print("Conversation memory: Enabled")
print("Long-term personal memory: Enabled")
print("Type 'exit' to stop chatting.\n")


while True:

    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Assistant: Goodbye! Have a great day.")
        break

    if not user_input:
        continue

    try:

        # Send message to Gemini
        response = chat.send_message(user_input)

        assistant_reply = response.text

        if assistant_reply is None:
            assistant_reply = "I couldn't generate a text response."

        print("\nAssistant:", assistant_reply)

        # Save conversation to SQLite
        save_message("user", user_input)
        save_message("model", assistant_reply)

    except Exception as error:

        print("\nSorry, something went wrong.")
        print("Error:", error)

    print()
