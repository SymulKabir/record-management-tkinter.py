import tkinter as tk
from tkinter import ttk
from app.ui.insert_view import InsertView
from app.ui.update_view import UpdateView
from app.db.connection import db_instance, db

class FormView:
    def __init__(self, root):
        self.show = {
            "insert_frame": False,
        }
        self.root = root
        db.execute("SELECT * FROM contacts")
        self.root.students = db.fetchall() 
        self.title_label = ttk.Label(root, text="Form View", foreground="blue")
        self.title_label.pack(pady=10)
        self.tree_view = ttk.Treeview(root, columns=("ID", "Name", "Phone"), show="headings")
        self.tree_view.heading("ID", text="ID")
        self.tree_view.heading("Name", text="Name")
        self.tree_view.heading("Phone", text="Phone")
        
        for id, name, phone in self.root.students:
            self.tree_view.insert("", "end", values=(id, name, phone))

        # self.tree_view.insert("", "end", values=("1", "John Doe", "01881"))
        self.tree_view.pack(padx=50)


        footer_frame = ttk.Frame(root)
        footer_frame.pack(fill="x", padx=10, pady=10)

        # Make all 3 columns expand equally
        footer_frame.columnconfigure(0, weight=1)
        footer_frame.columnconfigure(1, weight=1)
        footer_frame.columnconfigure(2, weight=1)

        insert_button = ttk.Button(
            footer_frame,
            text="Insert",
            command=self.open_insert_window
        )
        insert_button.grid(row=0, column=0, padx=5, sticky="ew")

        update_button = ttk.Button(
            footer_frame,
            text="Update",
            command=self.open_update_window
        )
        update_button.grid(row=0, column=1, padx=5, sticky="ew")

        delete_button = ttk.Button(
            footer_frame,
            text="Delete",
            command=self.open_delete_window
        )
        delete_button.grid(row=0, column=2, padx=5, sticky="ew")
        self.insert_view = InsertView(self)
        self.update_view = UpdateView(self)
        self.load_student()




    def open_insert_window(self):
        if self.show["insert_frame"]:
            self.insert_view.main_frame.place_forget()
        else:
            self.insert_view.main_frame.place(
                relx=0.5,
                rely=0.5,
                anchor="center",
                relwidth=1,
                relheight=1
            )

        self.show["insert_frame"] = not self.show["insert_frame"]
    
    def open_update_window(self):
        if self.update_view.main_frame.winfo_manager():
            self.update_view.main_frame.place_forgot()
        else:
            self.update_view.main_frame.place(
                relx=0.5,
                rely=0.5,
                anchor="center",
                relwidth=1,
                relheight=1
            )
            
            

    def open_delete_window(self):
        pass
    
    def load_student(self):
        # Remove all existing rows
        for item in self.tree_view.get_children():
            self.tree_view.delete(item)

        # Get latest data
        db.execute("SELECT * FROM contacts")
        students = db.fetchall()

        # Insert fresh data
        for student_id, name, phone in students:
            self.tree_view.insert(
                "",
                "end",
                values=(student_id, name, phone)
            )
        