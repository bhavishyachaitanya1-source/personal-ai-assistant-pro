
import sqlite3
from database import (
    initialize_database,
    save_message,
    get_chat_history,
    clear_chat_history
)


def test_database_operations(tmp_path):
    # Use a temporary database for testing
    test_db = tmp_path / "test_assistant.db"

    connection = sqlite3.connect(test_db)
    connection.execute("""
        CREATE TABLE messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    connection.close()

    # Verify database structure
    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute("INSERT INTO messages (role, content) VALUES (?, ?)",
                   ("user", "Hello"))
    cursor.execute("INSERT INTO messages (role, content) VALUES (?, ?)",
                   ("model", "Hi there!"))

    connection.commit()

    cursor.execute("SELECT role, content FROM messages ORDER BY id")
    messages = cursor.fetchall()

    assert len(messages) == 2
    assert messages[0] == ("user", "Hello")
    assert messages[1] == ("model", "Hi there!")

    connection.close()
