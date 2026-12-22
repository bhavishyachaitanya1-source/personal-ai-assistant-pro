
import sqlite3

DATABASE_NAME = "assistant.db"


def initialize_memory():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            memory_key TEXT UNIQUE NOT NULL,
            memory_value TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_memory(key, value):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO memories (memory_key, memory_value)
        VALUES (?, ?)
        ON CONFLICT(memory_key)
        DO UPDATE SET memory_value = excluded.memory_value
    """, (key, value))

    connection.commit()
    connection.close()


def get_memories():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT memory_key, memory_value FROM memories"
    )

    memories = cursor.fetchall()
    connection.close()

    return memories


def search_memory(key):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT memory_value FROM memories WHERE memory_key = ?",
        (key,)
    )

    result = cursor.fetchone()
    connection.close()

    if result:
        return result[0]

    return None


def save_personal_fact(key, value):
    save_memory(key, value)

    return f"Successfully saved: {key} = {value}"
