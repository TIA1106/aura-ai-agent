import sqlite3

DB_NAME = "aura_memory.db"
def create_reminders_table():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            task TEXT NOT NULL,
            reminder_time TEXT NOT NULL,
            status TEXT DEFAULT 'pending'
        )
    """)

    conn.commit()
    conn.close()
    
def save_reminder(user_id, task, reminder_time):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reminders (user_id, task, reminder_time)
        VALUES (?, ?, ?)
    """, (user_id, task, reminder_time))

    conn.commit()
    conn.close()
    
def get_reminders(user_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, task, reminder_time, status
        FROM reminders
        WHERE user_id = ?
        ORDER BY reminder_time
    """, (user_id,))

    reminders = cursor.fetchall()

    conn.close()

    return reminders

def delete_reminder(user_id, reminder_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM reminders
        WHERE user_id = ? AND id = ?
    """, (user_id, reminder_id))

    conn.commit()

    deleted = cursor.rowcount > 0

    conn.close()

    return deleted

def update_reminder(user_id, reminder_id, new_time):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE reminders
        SET reminder_time = ?
        WHERE user_id = ? AND id = ?
    """, (new_time, user_id, reminder_id))

    conn.commit()

    updated = cursor.rowcount > 0

    conn.close()

    return updated

from datetime import datetime

def get_due_reminders():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, user_id, task, reminder_time
        FROM reminders
        WHERE status = 'pending'
    """)

    reminders = cursor.fetchall()
    conn.close()

    now = datetime.now().astimezone()

    due_reminders = []

    for reminder in reminders:
        reminder_id, user_id, task, reminder_time = reminder

        scheduled_time = datetime.fromisoformat(reminder_time)

        if scheduled_time.tzinfo is None:
                scheduled_time = scheduled_time.astimezone()

        if scheduled_time <= now:
            due_reminders.append(reminder)

    return due_reminders


def mark_reminder_completed(reminder_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE reminders
        SET status = 'completed'
        WHERE id = ?
    """, (reminder_id,))

    conn.commit()
    conn.close()