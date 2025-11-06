import tkinter as tk
from tkinter import messagebox
from database.db import init_db, fetch_master_password, insert_master_password
from security.hash_master import hash_master_password, verify_master_password
from ui.app_window import AppWindow


# ------------------------------
#  Master Password Window
# ------------------------------

class MasterPasswordWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Password Manager - Login")
        self.geometry("350x200")
        self.resizable(False, False)

        tk.Label(self, text="🔐 Password Manager", font=("Arial", 16)).pack(pady=10)

        self.label = tk.Label(self, text="")
        self.label.pack()

        self.password_entry = tk.Entry(self, width=30, show="*")
        self.password_entry.pack(pady=10)

        self.submit_btn = tk.Button(self, text="Submit", command=self.submit)
        self.submit_btn.pack(pady=5)

        self.master_hash = fetch_master_password()

        if self.master_hash is None:
            self.label.config(text="Create Master Password:")
        else:
            self.label.config(text="Enter Master Password:")

    def submit(self):
        password = self.password_entry.get()

        if not password:
            messagebox.showwarning("Error", "Password cannot be empty")
            return

        if self.master_hash is None:
            # First time setup — store hashed master password
            hashed = hash_master_password(password)
            insert_master_password(hashed)

            messagebox.showinfo("Success", "Master password created!")
            self.open_main_app()

        else:
            # Verify master password
            if verify_master_password(password, self.master_hash):
                self.open_main_app()
            else:
                messagebox.showerror("Error", "Incorrect master password")

    def open_main_app(self):
        self.destroy()
        AppWindow().mainloop()


# ------------------------------
#  Application Entry Point
# ------------------------------

if __name__ == "__main__":
    # Create DB & tables if not exists
    init_db()

    # Open the login/setup window
    MasterPasswordWindow().mainloop()
