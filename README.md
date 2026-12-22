# 🤖 Personal AI Assistant Pro

An AI-powered personal assistant built with **Python, Google Gemini API, and SQLite**. It can answer questions, use Python tools, remember personal facts, manage notes, and track tasks.

## ✨ Features

- **AI Chatbot:** Conversational assistant powered by Google Gemini.
- **Function Calling:** Uses Python functions to perform calculations and other tasks.
- **Conversation History:** Stores chat messages in SQLite.
- **Long-Term Memory:** Saves and retrieves personal facts.
- **Notes Management:** Save and retrieve notes.
- **Task Management:** Add, list, and complete tasks.
- **System Instructions:** Controls the assistant's behavior and responses.

## 🛠️ Technologies

- Python
- Google Gemini API
- Google Gen AI SDK
- SQLite
- python-dotenv
- Requests
- Pytest

## 📁 Project Structure

```text
personal-ai-assistant/
│
├── main.py
├── tool_chatbot.py
├── tools.py
├── database.py
├── memory.py
├── productivity.py
├── prompt_playground.py
├── cat_fact.py
│
├── test_database.py
├── test_memory.py
├── test_productivity.py
├── test_tools.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd personal-ai-assistant
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Get a Gemini API key

Create an API key using [Google AI Studio](https://aistudio.google.com/apikey).

### 4. Configure environment variables

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never share or upload your API key.

### 5. Run the assistant

```bash
python tool_chatbot.py
```

Type `exit` to close the assistant.

The SQLite database is created automatically when the application initializes.

## 🧪 Run Tests

Run the automated tests using:

```bash
python -m pytest -v
```

## 🧠 Example Capabilities

You can ask the assistant to:

- Calculate 125 + 275.
- Calculate the square of 9.
- Remember your favourite programming language.
- Retrieve your saved career goal.
- Save a note about learning LangGraph.
- Add a task to your task list.
- Show your pending tasks.
- Mark a task as completed.

## 🔐 Security

- API keys are stored in a local `.env` file.
- `.env` is excluded through `.gitignore`.
- Local SQLite database files are excluded from Git.
- Never commit credentials or personal database contents.

## 🚧 Future Improvements

- Improve persistence of complete tool-call interactions.
- Add more robust error handling.
- Improve automated test coverage.
- Build a web-based user interface.
- Add more AI tools and integrations.
- Deploy the assistant online.

## 👨‍💻 About the Project

This project was developed as a practical learning project in **AI Engineering and AI Agent Development**.

It demonstrates working with LLM APIs, function calling, prompt engineering, persistent storage, and Python-based AI tools.

---

**Project:** Personal AI Assistant Pro  
**Status:** Working prototype — ongoing improvements.
