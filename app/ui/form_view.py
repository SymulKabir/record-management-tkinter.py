import tkinter as tk
from tkinter import ttk

from app.db.connection import db, TABLE_NAME
from app.ui.delete_view import DeleteView
from app.ui.insert_view import InsertView
from app.ui.update_view import UpdateView


class FormView:
    def __init__(self, root):
        self.root = root
        self.is_insert_visible = False

        self.title_label = ttk.Label(
            self.root,
            text="Student Management",
            foreground="blue",
        )
        self.title_label.pack(pady=10)

        self.tree_view = ttk.Treeview(
            self.root,
            columns=("ID", "Name", "Phone"),
            show="headings",
        )

        self.tree_view.heading("ID", text="ID")
        self.tree_view.heading("Name", text="Name")
        self.tree_view.heading("Phone", text="Phone")
        self.tree_view.pack(padx=50)

        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=10, pady=10)

        for column in range(3):
            button_frame.columnconfigure(column, weight=1)

        ttk.Button(
            button_frame,
            text="Insert",
            command=self.open_insert_window,
        ).grid(row=0, column=0, padx=5, sticky="ew")

        ttk.Button(
            button_frame,
            text="Update",
            command=self.open_update_window,
        ).grid(row=0, column=1, padx=5, sticky="ew")

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.open_delete_window,
        ).grid(row=0, column=2, padx=5, sticky="ew")

        self.insert_view = InsertView(self)
        self.update_view = UpdateView(self)
        self.delete_view = DeleteView(self)

        self.load_students()

    def open_insert_window(self):
        if self.is_insert_visible:
            self.insert_view.main_frame.place_forget()
        else:
            self.insert_view.main_frame.place(
                relx=0.5,
                rely=0.5,
                anchor="center",
                relwidth=1,
                relheight=1,
            )

        self.is_insert_visible = not self.is_insert_visible

    def open_update_window(self):
        if self.update_view.main_frame.winfo_manager():
            self.update_view.main_frame.place_forget()
        else:
            self.update_view.main_frame.place(
                relx=0.5,
                rely=0.5,
                anchor="center",
                relwidth=1,
                relheight=1,
            )

    def open_delete_window(self):
        if self.delete_view.main_frame.winfo_manager():
            self.delete_view.main_frame.place_forget()
        else:
            self.delete_view.main_frame.place(
                relx=0.5,
                rely=0.5,
                anchor="center",
                relwidth=1,
                relheight=1,
            )

    def load_students(self):
        self.tree_view.delete(*self.tree_view.get_children())

        db.execute(f"""
            SELECT id, name, phone
            FROM `{TABLE_NAME}`
            ORDER BY created_at ASC
        """)

        for student in db.fetchall():
            self.tree_view.insert("", "end", values=student)