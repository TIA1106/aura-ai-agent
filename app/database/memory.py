import sqlite3

DB_NAME = "aura_memory.db"


def create_memory_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            memory TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
    
def save_memory(user_id, memory):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Check whether this memory already exists for this user
    cursor.execute("""
        SELECT id FROM user_memory
        WHERE user_id = ? AND LOWER(TRIM(memory)) = LOWER(TRIM(?))
    """, (user_id, memory))

    existing_memory = cursor.fetchone()

    if existing_memory:
        conn.close()
        return False

    cursor.execute("""
        INSERT INTO user_memory (user_id, memory)
        VALUES (?, ?)
    """, (user_id, memory))

    conn.commit()
    conn.close()

    return True
    
def get_memories(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, memory, created_at
        FROM user_memory
        WHERE user_id = ?
        ORDER BY created_at
    """, (user_id,))

    memories = cursor.fetchall()
    conn.close()

    return memories

def delete_memory(user_id, memory_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM user_memory
        WHERE user_id = ? AND id = ?
    """, (user_id, memory_id))

    conn.commit()

    deleted = cursor.rowcount > 0

    conn.close()

    return deleted

def update_memory(user_id, memory_id, new_memory):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE user_memory
        SET memory = ?
        WHERE user_id = ? AND id = ?
    """, (new_memory, user_id, memory_id))

    conn.commit()

    updated = cursor.rowcount > 0

    conn.close()

    return updated

def format_memories(user_id):
    memories = get_memories(user_id)

    if not memories:
        return "No saved memories."

    return "\n".join(
        f"- {memory[1]}"
        for memory in memories
    )
    
def delete_all_memories(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM user_memory
        WHERE user_id = ?
    """, (user_id,))

    deleted_count = cursor.rowcount

    conn.commit()
    conn.close()

    return deleted_count