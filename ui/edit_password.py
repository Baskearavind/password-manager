import tkinter as tk
from tkinter import messagebox
from database.db import delete_password, update_password
from security.encrypt import encrypt_password


class EditPasswordWindow(tk.Toplevel):
    def __init__(self, parent, record_id, website, username, password):
        super().__init__(parent)

        self.title("Edit Password")
        self.geometry("350x300")
        self.record_id = record_id

        tk.Label(self, text="Edit Password", font=("Arial", 14)).pack(pady=10)

        self.website = self.create_entry("Website", website)
        self.username = self.create_entry("Username", username)
        self.password = self.create_entry("Password", password)

        tk.Button(self, text="Save Changes", command=self.save).pack(pady=5)
        tk.Button(self, text="Delete", fg="red", command=self.delete).pack(pady=5)

    def create_entry(self, label, value):
        tk.Label(self, text=label).pack()
        entry = tk.Entry(self, width=35)
        entry.insert(0, value)
        entry.pack(pady=5)
        return entry

    def save(self):
        website = self.website.get()
        username = self.username.get()
        password = self.password.get()

        if not website or not username or not password:
            messagebox.showwarning("Error", "All fields are required")
            return

        encrypted = encrypt_password(password)
        update_password(self.record_id, website, username, encrypted)

        messagebox.showinfo("Success", "Password updated")
        self.destroy()

    def delete(self):
        if messagebox.askyesno("Confirm", "Delete this password?"):
            delete_password(self.record_id)
            messagebox.showinfo("Deleted", "Password removed")
            self.destroy()
