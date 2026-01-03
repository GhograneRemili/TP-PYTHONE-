import tkinter as tk
from tkinter import messagebox
from database import Database


class PomodoroWindow:
    def __init__(self, task_id):
        self.task_id = task_id
        self.db = Database()

        self.root = tk.Tk()
        self.root.title("Pomodoro Timer")
        self.root.geometry("350x300")
        self.root.configure(bg="#1e1e2e")

        self.work_time = 25 * 60                   # 25 minutes
        self.time_left = self.work_time
        self.is_running = False

        self.label = tk.Label(
            self.root,
            text=self.format_time(self.time_left),
            font=("Segoe UI", 36, "bold"),
            fg="#f38ba8",
            bg="#1e1e2e"
        )
        self.label.pack(pady=20)

        tk.Button(
            self.root,
            text="▶️ Start",
            font=("Segoe UI", 12, "bold"),
            bg="#a6e3a1",
            fg="black",
            width=15,
            command=self.start
        ).pack(pady=8)

        tk.Button(
            self.root,
            text="⟲ Reset",
            font=("Segoe UI", 12),
            bg="#f38ba8",
            fg="black",
            width=15,
            command=self.reset
        ).pack(pady=5)

        self.root.mainloop()

    def format_time(self, seconds):
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes:02}:{secs:02}"

    def start(self):
        if not self.is_running:
            self.is_running = True
            self.countdown()

    def countdown(self):
        if self.is_running and self.time_left > 0:
            self.time_left -= 1
            self.label.config(text=self.format_time(self.time_left))
            self.root.after(1000, self.countdown)

        elif self.time_left == 0:
            self.is_running = False

            #   ربط Pomodoro بالـ Task
            self.db.add_pomodoro_session(self.task_id)

            messagebox.showinfo(
                "Pomodoro",
                "Pomodoro finished 🍅\n+25 minutes added to the task"
            )

            self.time_left = self.work_time
            self.label.config(text=self.format_time(self.time_left))

    def reset(self):
        self.is_running = False
        self.time_left = self.work_time
        self.label.config(text=self.format_time(self.time_left))
