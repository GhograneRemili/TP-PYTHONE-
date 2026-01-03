import tkinter as tk
from tkinter import messagebox
from auth import AuthService
from dashboard import Dashboard


class LoginWindow:
    def __init__(self):
        self.auth = AuthService()

        self.root = tk.Tk()
        self.root.title("Productivity App")
        self.root.geometry("350x400")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        # ===== Title =====
        tk.Label(
            self.root,
            text="Productivity App",
            font=("Segoe UI", 18, "bold"),
            fg="#cba6f7",
            bg="#1e1e2e"
        ).pack(pady=20)

        # ===== Username =====
        tk.Label(
            self.root,
            text="Username",
            font=("Segoe UI", 11),
            fg="white",
            bg="#1e1e2e"
        ).pack(pady=(10, 2))

        self.username_entry = tk.Entry(
            self.root,
            font=("Segoe UI", 11),
            width=25
        )
        self.username_entry.pack(pady=5)

        # ===== Password =====
        tk.Label(
            self.root,
            text="Password",
            font=("Segoe UI", 11),
            fg="white",
            bg="#1e1e2e"
        ).pack(pady=(10, 2))

        self.password_entry = tk.Entry(
            self.root,
            font=("Segoe UI", 11),
            width=25,
            show="*"
        )
        self.password_entry.pack(pady=5)

        # ===== Buttons =====
        tk.Button(
            self.root,
            text="Login",
            font=("Segoe UI", 11, "bold"),
            bg="#a6e3a1",
            fg="black",
            width=20,
            command=self.login
        ).pack(pady=(20, 8))

        tk.Button(
            self.root,
            text="Register",
            font=("Segoe UI", 11),
            bg="#f38ba8",
            fg="black",
            width=20,
            command=self.register
        ).pack()

        self.root.mainloop()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        user = self.auth.login(username, password)
        if user:
            self.root.destroy()
            Dashboard(user)
        else:
            messagebox.showerror("Login Failed", "Invalid credentials ❌")

    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning("Warning", "Please fill all fields ⚠️")
            return

        try:
            self.auth.register(username, password)
            messagebox.showinfo("Success", "Account created ✅")
        except:
            messagebox.showerror("Error", "Username already exists ❌")


if __name__ == "__main__":
    LoginWindow()