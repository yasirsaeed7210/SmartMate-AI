
import sqlite3
from pathlib import Path

# Database file location
DB_PATH = Path(__file__).resolve().parent / "chat_history.db"


def initialize_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create chats table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL DEFAULT 'New Chat',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create messages table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Check whether chat_id column already exists
    cursor.execute("PRAGMA table_info(messages)")
    columns = [column[1] for column in cursor.fetchall()]

    if "chat_id" not in columns:
        cursor.execute(
            "ALTER TABLE messages ADD COLUMN chat_id INTEGER"
        )

    # Preserve and assign all old messages to one previous chat
    cursor.execute("""
        SELECT id FROM chats
        WHERE title = 'Previous Conversations'
        ORDER BY id LIMIT 1
    """)
    previous_chat = cursor.fetchone()

    if previous_chat:
        previous_chat_id = previous_chat[0]
    else:
        cursor.execute("""
            INSERT INTO chats (title)
            VALUES ('Previous Conversations')
        """)
        previous_chat_id = cursor.lastrowid

    cursor.execute("""
        UPDATE messages
        SET chat_id = ?
        WHERE chat_id IS NULL
    """, (previous_chat_id,))

    # Create personal memory table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS personal_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            memory_key TEXT UNIQUE NOT NULL,
            memory_value TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def create_chat(title="New Chat"):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chats (title) VALUES (?)",
        (title,)
    )

    chat_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return chat_id


def get_chats():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, created_at
        FROM chats
        ORDER BY id DESC
    """)

    chats = cursor.fetchall()
    conn.close()

    return [
        {"id": chat_id, "title": title, "created_at": created_at}
        for chat_id, title, created_at in chats
    ]


def save_message(role, content, chat_id=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if chat_id is None:
        cursor.execute("""
            SELECT id FROM chats ORDER BY id DESC LIMIT 1
        """)
        result = cursor.fetchone()

        if result:
            chat_id = result[0]
        else:
            cursor.execute(
                "INSERT INTO chats (title) VALUES ('New Chat')"
            )
            chat_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO messages (role, content, chat_id)
        VALUES (?, ?, ?)
    """, (role, content, chat_id))

    conn.commit()
    conn.close()


def get_messages(chat_id=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if chat_id is None:
        cursor.execute("""
            SELECT role, content
            FROM messages
            ORDER BY id
        """)
    else:
        cursor.execute("""
            SELECT role, content
            FROM messages
            WHERE chat_id = ?
            ORDER BY id
        """, (chat_id,))

    messages = cursor.fetchall()
    conn.close()

    return [
        {"role": role, "content": content}
        for role, content in messages
    ]


def clear_messages(chat_id=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if chat_id is None:
        cursor.execute("DELETE FROM messages")
    else:
        cursor.execute(
            "DELETE FROM messages WHERE chat_id = ?",
            (chat_id,)
        )

    conn.commit()
    conn.close()


def save_memory(key, value):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO personal_memory
        (memory_key, memory_value)
        VALUES (?, ?)
    """, (key, value))

    conn.commit()
    conn.close()


def get_memories():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT memory_key, memory_value
        FROM personal_memory
    """)

    memories = cursor.fetchall()
    conn.close()

    return [
        {"key": key, "value": value}
        for key, value in memories
    ]
def update_chat_title(chat_id, title):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE chats
        SET title = ?
        WHERE id = ?
    """, (title, chat_id))

    conn.commit()
    conn.close()

def delete_chat(chat_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Delete messages of selected chat
    cursor.execute(
        "DELETE FROM messages WHERE chat_id = ?",
        (chat_id,)
    )

    # Delete selected chat
    cursor.execute(
        "DELETE FROM chats WHERE id = ?",
        (chat_id,)
    )

    conn.commit()
    conn.close()