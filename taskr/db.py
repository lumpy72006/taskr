import sqlite3
from pathlib import Path

from taskr.utils.dates import resolve_due_filter

DB_DIR = Path.home() / ".taskr"
DB_PATH = DB_DIR / "tasks.db"

def get_connection():
    DB_DIR.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # acces columns by name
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

def fetch_tasks(tag=None, due=None, priority=None, done=None, overdue=None):
    query = "SELECT * FROM tasks WHERE 1=1"
    params = []
    
    if tag:
        query += " AND tags LIKE ?"
        params.append(f"%{tag}%")
    if due:
        query += " AND due = ?"
        params.append(resolve_due_filter(due))
    if priority:
        query += " AND priority = ?"
        params.append(priority)
    if done is not None:
        query += " AND done = ?"
        params.append(1 if done else 0)

    if overdue is not None:
        # overdue implies not done
        query += " AND due < date('now') AND done = 0"


    query += " ORDER BY id"

    with get_connection() as conn:
        return conn.execute(query, params).fetchall()

def mark_done(task_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))

        # if no row matched the ID, rowcount will be 0
        if cursor.rowcount == 0:
            raise ValueError(f"No task with ID {task_id}")

def delete_task(task_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

        if cursor.rowcount == 0:
            raise ValueError(f"No task with ID {task_id}")

#def delete_all():
#    with get_connection() as conn:
#        conn.execute("DELETE FROM tasks")

#def mark_all_done():
#    with get_connection() as conn:
#        conn.execute("UPDATE tasks SET done = 1 WHERE done = 0")
