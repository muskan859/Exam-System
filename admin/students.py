import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import create_connection


class StudentsScreen:

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.build_ui()
        self.load_students()

    # =========================================================
    # MAIN UI
    # =========================================================

    def build_ui(self):

        self.main_frame = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        # -----------------------------------------------------
        # Header
        # -----------------------------------------------------

        header = tk.Frame(
            self.main_frame,
            bg="#1f2937",
            height=70
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        tk.Label(
            header,
            text="Student Management",
            font=("Segoe UI", 20, "bold"),
            fg="white",
            bg="#1f2937"
        ).pack(
            side="left",
            padx=25
        )

        # -----------------------------------------------------
        # Action bar
        # -----------------------------------------------------

        action_frame = tk.Frame(
            self.main_frame,
            bg="#f4f6f8"
        )

        action_frame.pack(
            fill="x",
            padx=20,
            pady=(20, 10)
        )

        ttk.Button(
            action_frame,
            text="+ ADD STUDENT",
            command=self.open_student_form
        ).pack(
            side="left",
            padx=(0, 8)
        )

        ttk.Button(
            action_frame,
            text="EDIT SELECTED",
            command=self.edit_selected
        ).pack(
            side="left",
            padx=5
        )

        ttk.Button(
            action_frame,
            text="DEACTIVATE",
            command=self.deactivate_selected
        ).pack(
            side="left",
            padx=5
        )

        ttk.Button(
            action_frame,
            text="REFRESH",
            command=self.load_students
        ).pack(
            side="left",
            padx=5
        )

        # -----------------------------------------------------
        # Search
        # -----------------------------------------------------

        search_frame = tk.Frame(
            self.main_frame,
            bg="#f4f6f8"
        )

        search_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        tk.Label(
            search_frame,
            text="Search:",
            font=("Segoe UI", 10, "bold"),
            bg="#f4f6f8"
        ).pack(
            side="left"
        )

        self.search_var = tk.StringVar()

        self.search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            width=40
        )

        self.search_entry.pack(
            side="left",
            padx=10
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.search_students()
        )

        ttk.Button(
            search_frame,
            text="CLEAR",
            command=self.clear_search
        ).pack(
            side="left"
        )

        # -----------------------------------------------------
        # Student table
        # -----------------------------------------------------

        table_container = tk.Frame(
            self.main_frame,
            bg="white",
            bd=1,
            relief="solid"
        )

        table_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        columns = (
            "id",
            "registration_no",
            "name",
            "email",
            "phone",
            "status",
            "created_at"
        )

        self.tree = ttk.Treeview(
            table_container,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # -----------------------------------------------------
        # Headings
        # -----------------------------------------------------

        self.tree.heading(
            "id",
            text="ID"
        )

        self.tree.heading(
            "registration_no",
            text="Registration No."
        )

        self.tree.heading(
            "name",
            text="Student Name"
        )

        self.tree.heading(
            "email",
            text="Email"
        )

        self.tree.heading(
            "phone",
            text="Phone"
        )

        self.tree.heading(
            "status",
            text="Status"
        )

        self.tree.heading(
            "created_at",
            text="Created"
        )

        # -----------------------------------------------------
        # Columns
        # -----------------------------------------------------

        self.tree.column(
            "id",
            width=55,
            anchor="center"
        )

        self.tree.column(
            "registration_no",
            width=150,
            anchor="center"
        )

        self.tree.column(
            "name",
            width=220
        )

        self.tree.column(
            "email",
            width=230
        )

        self.tree.column(
            "phone",
            width=140
        )

        self.tree.column(
            "status",
            width=100,
            anchor="center"
        )

        self.tree.column(
            "created_at",
            width=160,
            anchor="center"
        )

        # -----------------------------------------------------
        # Scrollbars
        # -----------------------------------------------------

        vertical_scroll = ttk.Scrollbar(
            table_container,
            orient="vertical",
            command=self.tree.yview
        )

        horizontal_scroll = ttk.Scrollbar(
            table_container,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        vertical_scroll.pack(
            side="right",
            fill="y"
        )

        horizontal_scroll.pack(
            side="bottom",
            fill="x"
        )

        self.tree.bind(
            "<Double-1>",
            lambda event: self.edit_selected()
        )

        # -----------------------------------------------------
        # Bottom information
        # -----------------------------------------------------

        self.status_label = tk.Label(
            self.main_frame,
            text="Students: 0",
            font=("Segoe UI", 10, "bold"),
            bg="#f4f6f8",
            fg="#374151"
        )

        self.status_label.pack(
            anchor="w",
            padx=20,
            pady=(5, 15)
        )

    # =========================================================
    # LOAD STUDENTS
    # =========================================================

    def load_students(self):

        self.display_students()

    # =========================================================
    # DISPLAY STUDENTS
    # =========================================================

    def display_students(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        search_text = self.search_var.get().strip()

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to database."
            )

            return

        cursor = None

        try:

            cursor = connection.cursor(dictionary=True)

            if search_text:

                search_pattern = f"%{search_text}%"

                cursor.execute(
                    """
                    SELECT
                        id,
                        registration_no,
                        name,
                        email,
                        phone,
                        is_active,
                        created_at
                    FROM students
                    WHERE
                        registration_no LIKE %s
                        OR name LIKE %s
                        OR email LIKE %s
                        OR phone LIKE %s
                    ORDER BY id DESC
                    """,
                    (
                        search_pattern,
                        search_pattern,
                        search_pattern,
                        search_pattern
                    )
                )

            else:

                cursor.execute(
                    """
                    SELECT
                        id,
                        registration_no,
                        name,
                        email,
                        phone,
                        is_active,
                        created_at
                    FROM students
                    ORDER BY id DESC
                    """
                )

            students = cursor.fetchall()

            for student in students:

                if student["is_active"]:
                    status = "ACTIVE"
                else:
                    status = "INACTIVE"

                created_at = student["created_at"]

                if created_at:
                    created_at = created_at.strftime(
                        "%d-%m-%Y %H:%M"
                    )

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        student["id"],
                        student["registration_no"],
                        student["name"],
                        student["email"] or "",
                        student["phone"] or "",
                        status,
                        created_at or ""
                    )
                )

            self.status_label.config(
                text=f"Students: {len(students)}"
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not load students.\n\n{error}"
            )

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =========================================================
    # SEARCH
    # =========================================================

    def search_students(self):

        self.display_students()

    # =========================================================
    # CLEAR SEARCH
    # =========================================================

    def clear_search(self):

        self.search_var.set("")

        self.display_students()

        self.search_entry.focus()

    # =========================================================
    # OPEN ADD FORM
    # =========================================================

    def open_student_form(self, student=None):

        window = tk.Toplevel(
            self.root
        )

        if student:

            window.title(
                "Edit Student"
            )

        else:

            window.title(
                "Add Student"
            )

        window.geometry(
            "500x650"
        )

        window.resizable(
            False,
            False
        )

        window.configure(
            bg="#f4f6f8"
        )

        # -----------------------------------------------------
        # Header
        # -----------------------------------------------------

        header = tk.Frame(
            window,
            bg="#1f2937",
            height=65
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        header_text = (
            "Edit Student"
            if student
            else
            "Add New Student"
        )

        tk.Label(
            header,
            text=header_text,
            font=("Segoe UI", 18, "bold"),
            fg="white",
            bg="#1f2937"
        ).pack(
            side="left",
            padx=20
        )

        # -----------------------------------------------------
        # Form
        # -----------------------------------------------------

        form = tk.Frame(
            window,
            bg="white",
            bd=1,
            relief="solid"
        )

        form.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # -----------------------------------------------------
        # Registration Number
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Registration Number *",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        registration_entry = ttk.Entry(
            form
        )

        registration_entry.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Name
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Student Name *",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        name_entry = ttk.Entry(
            form
        )

        name_entry.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Email
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Email",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        email_entry = ttk.Entry(
            form
        )

        email_entry.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Phone
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Phone",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        phone_entry = ttk.Entry(
            form
        )

        phone_entry.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Active Status
        # -----------------------------------------------------

        active_var = tk.BooleanVar(
            value=True
        )

        if student:

            active_var.set(
                bool(student["is_active"])
            )

        ttk.Checkbutton(
            form,
            text="Student is Active",
            variable=active_var
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        # -----------------------------------------------------
        # Load existing student data
        # -----------------------------------------------------

        if student:

            registration_entry.insert(
                0,
                student["registration_no"]
            )

            name_entry.insert(
                0,
                student["name"]
            )

            email_entry.insert(
                0,
                student["email"] or ""
            )

            phone_entry.insert(
                0,
                student["phone"] or ""
            )

        # -----------------------------------------------------
        # Buttons
        # -----------------------------------------------------

        button_frame = tk.Frame(
            form,
            bg="white"
        )

        button_frame.pack(
            fill="x",
            padx=20,
            pady=25
        )

        ttk.Button(
            button_frame,
            text="SAVE",
            command=lambda: self.save_student(
                window,
                student,
                registration_entry,
                name_entry,
                email_entry,
                phone_entry,
                active_var
            )
        ).pack(
            side="left",
            padx=(0, 10)
        )

        ttk.Button(
            button_frame,
            text="CANCEL",
            command=window.destroy
        ).pack(
            side="left"
        )

        registration_entry.focus()

    # =========================================================
    # SAVE STUDENT
    # =========================================================

    def save_student(
        self,
        window,
        student,
        registration_entry,
        name_entry,
        email_entry,
        phone_entry,
        active_var
    ):

        registration_no = (
            registration_entry.get().strip()
        )

        name = (
            name_entry.get().strip()
        )

        email = (
            email_entry.get().strip()
        )

        phone = (
            phone_entry.get().strip()
        )

        is_active = active_var.get()

        # -----------------------------------------------------
        # Validation
        # -----------------------------------------------------

        if not registration_no:

            messagebox.showwarning(
                "Validation",
                "Please enter registration number."
            )

            registration_entry.focus()

            return

        if not name:

            messagebox.showwarning(
                "Validation",
                "Please enter student name."
            )

            name_entry.focus()

            return

        # -----------------------------------------------------
        # Database
        # -----------------------------------------------------

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to database."
            )

            return

        cursor = None

        try:

            cursor = connection.cursor()

            if student:

                cursor.execute(
                    """
                    UPDATE students
                    SET
                        registration_no = %s,
                        name = %s,
                        email = %s,
                        phone = %s,
                        is_active = %s
                    WHERE id = %s
                    """,
                    (
                        registration_no,
                        name,
                        email or None,
                        phone or None,
                        is_active,
                        student["id"]
                    )
                )

                message = "Student updated successfully."

            else:

                cursor.execute(
                    """
                    INSERT INTO students
                    (
                        registration_no,
                        name,
                        email,
                        phone,
                        is_active
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                    """,
                    (
                        registration_no,
                        name,
                        email or None,
                        phone or None,
                        is_active
                    )
                )

                message = "Student added successfully."

            connection.commit()

            messagebox.showinfo(
                "Success",
                message
            )

            window.destroy()

            self.load_students()

        except Exception as error:

            connection.rollback()

            error_text = str(error)

            if "Duplicate entry" in error_text:

                messagebox.showerror(
                    "Duplicate Registration",
                    (
                        "This registration number already exists.\n\n"
                        "Please use a different registration number."
                    )
                )

            else:

                messagebox.showerror(
                    "Database Error",
                    f"Could not save student.\n\n{error}"
                )

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =========================================================
    # EDIT SELECTED
    # =========================================================

    def edit_selected(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a student first."
            )

            return

        item = self.tree.item(
            selected[0]
        )

        student_id = item["values"][0]

        student = self.get_student(
            student_id
        )

        if student:

            self.open_student_form(
                student
            )

    # =========================================================
    # GET STUDENT
    # =========================================================

    def get_student(self, student_id):

        connection = create_connection()

        if not connection:
            return None

        cursor = None

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            cursor.execute(
                """
                SELECT
                    id,
                    registration_no,
                    name,
                    email,
                    phone,
                    is_active
                FROM students
                WHERE id = %s
                """,
                (student_id,)
            )

            return cursor.fetchone()

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not load student.\n\n{error}"
            )

            return None

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =========================================================
    # DEACTIVATE STUDENT
    # =========================================================

    def deactivate_selected(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a student first."
            )

            return

        item = self.tree.item(
            selected[0]
        )

        values = item["values"]

        student_id = values[0]
        student_name = values[2]
        current_status = values[5]

        if current_status == "INACTIVE":

            messagebox.showinfo(
                "Already Inactive",
                "This student is already inactive."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Deactivation",
            (
                f"Are you sure you want to deactivate:\n\n"
                f"{student_name}\n\n"
                "The student's record will remain in the database."
            )
        )

        if not confirm:
            return

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to database."
            )

            return

        cursor = None

        try:

            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE students
                SET is_active = FALSE
                WHERE id = %s
                """,
                (student_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Student has been deactivated."
            )

            self.load_students()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Database Error",
                f"Could not deactivate student.\n\n{error}"
            )

        finally:

            if cursor:
                cursor.close()

            connection.close()


# =============================================================
# COMPATIBILITY ALIAS
# =============================================================

Students = StudentsScreen