import tkinter as tk
from tkinter import messagebox
from database import Database
from pomodoro import PomodoroWindow


class Dashboard:
    def __init__(self, user):
        self.user = user
        self.db = Database()

        self.root = tk.Tk()
        self.root.title("Productivity App - Dashboard")
        self.root.geometry("500x500")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        # ===== Title =====
        tk.Label(
            self.root,
            text=f"Welcome, {user[1]} 👋",
            font=("Segoe UI", 16, "bold"),
            fg="#cba6f7",
            bg="#1e1e2e"
        ).pack(pady=15)

        # ===== Add Task =====
        self.task_entry = tk.Entry(
            self.root,
            font=("Segoe UI", 11),
            width=30
        )
        self.task_entry.pack(pady=5)

        tk.Button(
            self.root,
            text="➕ Add Task",
            font=("Segoe UI", 11, "bold"),
            bg="#a6e3a1",
            fg="black",
            width=20,
            command=self.add_task
        ).pack(pady=10)

        # ===== Task List =====
        self.task_list = tk.Listbox(
            self.root,
            width=60,
            height=12,
            font=("Segoe UI", 10),
            bg="#313244",
            fg="white",
            selectbackground="#cba6f7"
        )
        self.task_list.pack(pady=10)

        # ===== Buttons =====
        tk.Button(
            self.root,
            text="✔️ Mark as Done",
            font=("Segoe UI", 10),
            bg="#89b4fa",
            fg="black",
            width=20,
            command=self.complete_task
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="🍅 Start Pomodoro",
            font=("Segoe UI", 10, "bold"),
            bg="#f38ba8",
            fg="black",
            width=20,
            command=self.open_pomodoro
        ).pack(pady=5)

        self.load_tasks()
        self.root.mainloop()

    def add_task(self):
        title = self.task_entry.get()
        if not title:
            return

        self.db.add_task(self.user[0], title)
        self.task_entry.delete(0, tk.END)
        self.load_tasks()

    def load_tasks(self):
        self.task_list.delete(0, tk.END)
        tasks = self.db.get_tasks(self.user[0])

        for task in tasks:
            task_id = task[0]
            title = task[1]
            completed = task[2]
            time_spent = task[3]
            pomodoro = task[4]

            status = "✔️" if completed else "❌"

            self.task_list.insert(
                tk.END,
                f"{task_id} - {title} {status} | ⏱️ {time_spent} min | 🍅 {pomodoro}"
            )

    def complete_task(self):
        selected = self.task_list.get(tk.ACTIVE)
        if not selected:
            return

        task_id = int(selected.split(" - ")[0])
        self.db.complete_task(task_id)
        self.load_tasks()

    def open_pomodoro(self):
        selected = self.task_list.get(tk.ACTIVE)

        if not selected:
            messagebox.showwarning(
                "Pomodoro",
                "Please select a task first ⚠️"
            )
            return

        task_id = int(selected.split(" - ")[0])
        PomodoroWindow(task_id)