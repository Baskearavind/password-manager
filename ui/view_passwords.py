import tkinter as tk
from tkinter import ttk
from database.db import get_all_passwords
from ui.edit_password import EditPasswordWindow
from security.encrypt import decrypt_password


class ViewPasswordsFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Saved Passwords", font=("Arial", 16)).pack(pady=10)

        # Search bar
        search_frame = tk.Frame(self)
        search_frame.pack(pady=5)

        tk.Label(search_frame, text="Search:").pack(side="left")
        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left", padx=5)
        tk.Button(search_frame, text="Go", command=self.load_passwords).pack(side="left")

        # Table
        self.tree = ttk.Treeview(self, columns=("Website", "Username", "Password"), show="headings")
        self.tree.heading("Website", text="Website")
        self.tree.heading("Username", text="Username")
        self.tree.heading("Password", text="Password")
        self.tree.pack(expand=True, fill="both", pady=10)

        # Bind double-click to edit
        self.tree.bind("<Double-1>", self.open_edit_window)

        self.load_passwords()

    def load_passwords(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        search_text = self.search_entry.get().lower()

        rows = get_all_passwords()
        for row in rows:
            pid, website, username, encrypted_pass, _ = row
            decrypted_pass = decrypt_password(encrypted_pass)

            if search_text in website.lower():
                self.tree.insert("", "end", values=(website, username, decrypted_pass), iid=pid)

    def open_edit_window(self, event):
        selected = self.tree.focus()
        if not selected:
            return

        values = self.tree.item(selected, "values")
        website, username, password = values
        EditPasswordWindow(self, selected, website, username, password)
