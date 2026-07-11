import tkinter as tk

from app.db.connection import db, db_instance, TABLE_NAME


class UpdateView:
    def __init__(self, form_view):
        self.form_view = form_view
        self.root = form_view.root

        self.input = {
            "id": "",
            "name": "",
            "phone": "",
        }

        self.main_frame = tk.Frame(
            self.root,
            bg="#444444",
        )

        self.inner_container = tk.Frame(
            self.main_frame,
            bg="white",
            bd=1,
            relief="solid",
            padx=25,
            pady=20,
        )

        self.inner_container.place(
            relx=0.5,
            rely=0.42,
            anchor="center",
        )

        tk.Label(
            self.inner_container,
            text="Update Contact",
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#2c3e50",
        ).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        self.entries = {}

        for row, field in enumerate(("id", "name", "phone"), start=1):
            self.entries[field] = self.create_field(field.title(), row)

        self.form_message = tk.Label(
            self.inner_container,
            bg="white",
            font=("Segoe UI", 10),
        )

        button_frame = tk.Frame(
            self.inner_container,
            bg="white",
        )

        button_frame.grid(
            row=5,
            column=0,
            columnspan=2,
            pady=(10, 0),
        )

        tk.Button(
            button_frame,
            text="Cancel",
            command=self.close_modal,
            cursor="hand2",
            padx=15,
            pady=8,
        ).grid(row=0, column=0, padx=(0, 10))

        tk.Button(
            button_frame,
            text="Update",
            command=self.update_contact,
            cursor="hand2",
            padx=15,
            pady=8,
        ).grid(row=0, column=1)

    def create_field(self, label, row):
        tk.Label(
            self.inner_container,
            text=label,
            bg="white",
            fg="#495057",
            font=("Segoe UI", 11),
        ).grid(
            row=row,
            column=0,
            sticky="e",
            padx=(0, 15),
            pady=8,
        )

        entry = tk.Entry(
            self.inner_container,
            font=("Segoe UI", 11),
            width=30,
        )

        entry.grid(
            row=row,
            column=1,
            sticky="ew",
            pady=8,
        )

        field = label.lower()

        entry.bind(
            "<KeyRelease>",
            lambda event, key=field: self.handle_input_change(event, key),
        )

        return entry

    def handle_input_change(self, event, field):
        self.input[field] = event.widget.get()

    def reset_form(self):
        self.input = {
            "id": "",
            "name": "",
            "phone": "",
        }

        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def show_message(self, message, color="green", duration=2000):
        self.form_message.config(
            text=message,
            fg=color,
        )

        self.form_message.grid(
            row=4,
            column=0,
            columnspan=2,
            pady=(5, 0),
        )

        self.root.after(
            duration,
            self.form_message.grid_forget,
        )

    def close_modal(self):
        self.reset_form()
        self.main_frame.place_forget()

    def update_contact(self):
        try:
            db.execute(
                f"SELECT id FROM `{TABLE_NAME}` WHERE id = %s",
                (self.input["id"],),
            )

            if db.fetchone() is None:
                self.show_message(
                    "Student not found!",
                    color="red",
                    duration=3000,
                )
                return

            db.execute(
                f"""
                UPDATE `{TABLE_NAME}`
                SET name = %s,
                    phone = %s
                WHERE id = %s
                """,
                (
                    self.input["name"],
                    self.input["phone"],
                    self.input["id"],
                ),
            )

            db_instance.commit()

            self.form_view.load_students()

            self.show_message(
                "Student updated successfully!",
                color="green",
                duration=1000,
            )

            self.close_modal()

        except Exception as error:
            db_instance.rollback()

            self.show_message(
                "Failed to update student!",
                color="red",
            )

            print(error)