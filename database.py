import sqlite3


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("productivity.db")
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        # Users table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
        """)

        # Tasks table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            time_spent INTEGER DEFAULT 0,
            pomodoro_count INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """)

        self.conn.commit()

    # ===== Users =====
    def add_user(self, username, password_hash):
        self.cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash)
        )
        self.conn.commit()

    def get_user(self, username):
        self.cursor.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )
        return self.cursor.fetchone()

    # ===== Tasks =====
    def add_task(self, user_id, title):
        self.cursor.execute(
            "INSERT INTO tasks (user_id, title) VALUES (?, ?)",
            (user_id, title)
        )
        self.conn.commit()

    def get_tasks(self, user_id):
        self.cursor.execute("""
        SELECT id, title, completed, time_spent, pomodoro_count
        FROM tasks
        WHERE user_id = ?
        """, (user_id,))
        return self.cursor.fetchall()

    def complete_task(self, task_id):
        self.cursor.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,)
        )
        self.conn.commit()

    # ===== Pomodoro =====
    def add_pomodoro_session(self, task_id):
        self.cursor.execute("""
        UPDATE tasks
        SET time_spent = time_spent + 25,
            pomodoro_count = pomodoro_count + 1
        WHERE id = ?
        """, (task_id,))
        self.conn.commit()