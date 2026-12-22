
import sqlite3

DATABASE_NAME = "assistant.db"


def initialize_productivity():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            note TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_note(note: str) -> str:
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO notes (note) VALUES (?)",
        (note,)
    )

    connection.commit()
    connection.close()

    return "Note saved successfully!"


def get_notes() -> str:
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT id, note FROM notes ORDER BY id DESC")
    notes = cursor.fetchall()

    connection.close()

    if not notes:
        return "No notes found."

    return "\n".join(
        f"Note ID: {note_id} | Note: {note}"
        for note_id, note in notes
    )


def add_task(task: str) -> str:
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (task) VALUES (?)",
        (task,)
    )

    connection.commit()
    connection.close()

    return "Task added successfully!"


def get_tasks() -> str:
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, task, status FROM tasks ORDER BY id DESC"
    )

    tasks = cursor.fetchall()
    connection.close()

    if not tasks:
        return "No tasks found."

    return "\n".join(
        f"Task ID: {task_id} | Task: {task} | Status: {status}"
        for task_id, task, status in tasks
    )


def complete_task(task_id: int) -> str:
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET status = 'completed' WHERE id = ?",
        (task_id,)
    )

    updated = cursor.rowcount

    connection.commit()
    connection.close()

    if updated:
        return "Task marked as completed!"

    return "Task ID not found."
