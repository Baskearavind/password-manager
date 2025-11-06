import tkinter as tk
from tkinter import ttk
from ui.add_password import AddPasswordFrame
from ui.view_passwords import ViewPasswordsFrame


class AppWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Password Manager")
        self.geometry("600x400")
        self.resizable(False, False)

        # Navigation Buttons
        nav_frame = tk.Frame(self)
        nav_frame.pack(side=tk.TOP, fill="x", pady=10)

        ttk.Button(nav_frame, text="Add Password", command=self.show_add).pack(side="left", padx=10)
        ttk.Button(nav_frame, text="View Passwords", command=self.show_view).pack(side="left", padx=10)

        # Dynamic area
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.current_frame = None
        self.show_add()

    def show_add(self):
        self.switch_frame(AddPasswordFrame)

    def show_view(self):
        self.switch_frame(ViewPasswordsFrame)

    def switch_frame(self, frame_class):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = frame_class(self.container)
        self.current_frame.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = AppWindow()
    app.mainloop()
