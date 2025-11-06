import tkinter as tk
from tkinter import messagebox
from database.db import add_password
from security.encrypt import encrypt_password


class AddPasswordFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Add New Password", font=("Arial", 16)).pack(pady=10)

        # Form fields
        self.website = self.create_entry("Website")
        self.username = self.create_entry("Username")
        self.password = self.create_entry("Password")

        tk.Button(self, text="Save Password", command=self.save_password).pack(pady=10)

    def create_entry(self, label_text):
        tk.Label(self, text=label_text).pack()
        entry = tk.Entry(self, width=40)
        entry.pack(pady=5)
        return entry

    def save_password(self):
        website = self.website.get()
        username = self.username.get()
        password = self.password.get()

        if not website or not username or not password:
            messagebox.showwarning("Error", "All fields are required")
            return

        encrypted = encrypt_password(password)
        add_password(website, username, encrypted)

        messagebox.showinfo("Success", "Password saved successfully")

        self.website.delete(0, tk.END)
        self.username.delete(0, tk.END)
        self.password.delete(0, tk.END)
