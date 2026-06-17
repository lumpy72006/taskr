import sqlite3
from pathlib import Path

DB_DIR = Path.home() / ".taskr"
DB_PATH = DB_DIR / "tasks.db"

def get_connection():
    DB_DIR.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT NOT NULL,
                done        INTEGER DEFAULT 0,
                priority    TEXT DEFAULT 'medium',
                due         TEXT,
                tags        TEXT,
                created     TEXT NOT NULL
            )
        """)

def insert_task(title, priority="medium", due=None, tags=None):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO tasks (title, priority, due, tags, created) VALUES (?, ?, ?, ?, datetime('now'))",
            (title, priority, due, tags)
        )
        task_id = cursor.lastrowid
        return task_id

def fetch_all_tasks():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM tasks ORDER BY id").fetchall()

def mark_done(task_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))

        if cursor.rowcount == 0:
            raise ValueError(f"No task with ID {task_id}")

def delete_task(task_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

        # if no row matched the ID, rowcount will be 0
        if cursor.rowcount == 0:
            raise ValueError(f"No task with ID {task_id}")

def fetch_overdue_tasks():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM tasks WHERE due < date('now') AND done = 0"
        ).fetchall()

def delete_all():
    with get_connection() as conn:
        conn.execute("DELETE FROM tasks")

def mark_all_done():
    with get_connection() as conn:
        conn.execute("UPDATE tasks SET done = 1 WHERE done = 0")
