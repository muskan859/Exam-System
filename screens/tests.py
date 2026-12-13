import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import create_connection


class TestsScreen:

    def __init__(self, root, user):

        self.root = root
        self.content_frame = root
        self.user = user

        self.build_ui()
        self.load_tests()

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

        title_label = tk.Label(
            header,
            text="Test Management",
            font=("Segoe UI", 20, "bold"),
            fg="white",
            bg="#1f2937"
        )

        title_label.pack(
            side="left",
            padx=25
        )

        # -----------------------------------------------------
        # Top action area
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
            text="+ CREATE NEW TEST",
            command=self.open_create_test
        ).pack(
            side="left",
            padx=(0, 8)
        )

        ttk.Button(
            action_frame,
            text="REFRESH",
            command=self.load_tests
        ).pack(
            side="left"
        )

        # -----------------------------------------------------
        # Information label
        # -----------------------------------------------------

        info_label = tk.Label(
            self.main_frame,
            text="Select a test below to manage its questions.",
            font=("Segoe UI", 10),
            bg="#f4f6f8",
            fg="#6b7280"
        )

        info_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 8)
        )

        # -----------------------------------------------------
        # Tree container
        # -----------------------------------------------------

        tree_container = tk.Frame(
            self.main_frame,
            bg="white",
            bd=1,
            relief="solid"
        )

        tree_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        columns = (
            "id",
            "title",
            "duration",
            "questions",
            "marks",
            "pass_marks",
            "status"
        )

        self.tree = ttk.Treeview(
            tree_container,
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
            "title",
            text="Test Title"
        )

        self.tree.heading(
            "duration",
            text="Duration"
        )

        self.tree.heading(
            "questions",
            text="Questions"
        )

        self.tree.heading(
            "marks",
            text="Total Marks"
        )

        self.tree.heading(
            "pass_marks",
            text="Pass Marks"
        )

        self.tree.heading(
            "status",
            text="Status"
        )

        # -----------------------------------------------------
        # Columns
        # -----------------------------------------------------

        self.tree.column(
            "id",
            width=60,
            anchor="center"
        )

        self.tree.column(
            "title",
            width=280
        )

        self.tree.column(
            "duration",
            width=110,
            anchor="center"
        )

        self.tree.column(
            "questions",
            width=100,
            anchor="center"
        )

        self.tree.column(
            "marks",
            width=110,
            anchor="center"
        )

        self.tree.column(
            "pass_marks",
            width=110,
            anchor="center"
        )

        self.tree.column(
            "status",
            width=120,
            anchor="center"
        )

        # -----------------------------------------------------
        # Scrollbar
        # -----------------------------------------------------

        scrollbar = ttk.Scrollbar(
            tree_container,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # Double click also opens question management

        self.tree.bind(
            "<Double-1>",
            lambda event: self.open_manage_questions()
        )

        # -----------------------------------------------------
        # Bottom buttons
        # -----------------------------------------------------

        button_frame = tk.Frame(
            self.main_frame,
            bg="#f4f6f8"
        )

        button_frame.pack(
            fill="x",
            padx=20,
            pady=(10, 20)
        )

        ttk.Button(
            button_frame,
            text="MANAGE QUESTIONS",
            command=self.open_manage_questions
        ).pack(
            side="left",
            padx=(0, 8)
        )

        ttk.Button(
            button_frame,
            text="REFRESH",
            command=self.load_tests
        ).pack(
            side="left"
        )

    # =========================================================
    # LOAD TESTS
    # =========================================================

    def load_tests(self):

        # Clear existing rows

        for item in self.tree.get_children():

            self.tree.delete(item)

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

            cursor.execute(
                """
                SELECT
                    id,
                    title,
                    duration_minutes,
                    total_questions,
                    total_marks,
                    pass_marks,
                    status
                FROM tests
                ORDER BY id DESC
                """
            )

            tests = cursor.fetchall()

            for test in tests:

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        test["id"],
                        test["title"],
                        f"{test['duration_minutes']} min",
                        test["total_questions"],
                        test["total_marks"],
                        test["pass_marks"],
                        test["status"]
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not load tests.\n\n{error}"
            )

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =========================================================
    # CREATE TEST WINDOW
    # =========================================================

    def open_create_test(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Create New Test"
        )

        window.geometry(
            "520x650"
        )

        window.resizable(
            True,
            True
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

        tk.Label(
            header,
            text="Create New Test",
            font=("Segoe UI", 18, "bold"),
            fg="white",
            bg="#1f2937"
        ).pack(
            side="left",
            padx=20
        )

        # -----------------------------------------------------
        # Form container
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
        # Title
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Test Title *",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        title_entry = ttk.Entry(
            form
        )

        title_entry.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Description
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Description",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        description_text = tk.Text(
            form,
            height=5,
            font=("Segoe UI", 10)
        )

        description_text.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Duration
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Duration (minutes) *",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        duration_entry = ttk.Entry(
            form
        )

        duration_entry.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Total Marks
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Total Marks",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        marks_entry = ttk.Entry(
            form
        )

        marks_entry.insert(
            0,
            "0"
        )

        marks_entry.pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # Pass Marks
        # -----------------------------------------------------

        tk.Label(
            form,
            text="Pass Marks",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        pass_marks_entry = ttk.Entry(
            form
        )

        pass_marks_entry.insert(
            0,
            "0"
        )

        pass_marks_entry.pack(
            fill="x",
            padx=20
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
            text="CREATE TEST",
            command=lambda: self.create_test(
                window,
                title_entry,
                description_text,
                duration_entry,
                marks_entry,
                pass_marks_entry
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

    # =========================================================
    # CREATE TEST
    # =========================================================

    def create_test(
        self,
        window,
        title_entry,
        description_text,
        duration_entry,
        marks_entry,
        pass_marks_entry
    ):

        title = title_entry.get().strip()

        description = description_text.get(
            "1.0",
            "end"
        ).strip()

        duration = duration_entry.get().strip()
        total_marks = marks_entry.get().strip()
        pass_marks = pass_marks_entry.get().strip()

        # -----------------------------------------------------
        # Validation
        # -----------------------------------------------------

        if not title:

            messagebox.showwarning(
                "Validation",
                "Please enter a test title."
            )

            return

        if not duration:

            messagebox.showwarning(
                "Validation",
                "Please enter duration."
            )

            return

        try:

            duration = int(duration)

            if duration <= 0:

                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Validation",
                "Duration must be a positive whole number."
            )

            return

        try:

            total_marks = float(total_marks)

            if total_marks < 0:

                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Validation",
                "Total marks must be a valid number."
            )

            return

        try:

            pass_marks = float(pass_marks)

            if pass_marks < 0:

                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Validation",
                "Pass marks must be a valid number."
            )

            return

        if pass_marks > total_marks:

            messagebox.showwarning(
                "Validation",
                "Pass marks cannot be greater than total marks."
            )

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

            cursor.execute(
                """
                INSERT INTO tests
                (
                    title,
                    description,
                    duration_minutes,
                    total_questions,
                    total_marks,
                    pass_marks,
                    status,
                    created_by
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    title,
                    description,
                    duration,
                    0,
                    total_marks,
                    pass_marks,
                    "DRAFT",
                    self.user["id"]
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Test created successfully."
            )

            window.destroy()

            self.load_tests()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Database Error",
                f"Could not create test.\n\n{error}"
            )

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =========================================================
    # MANAGE QUESTIONS
    # =========================================================

    def open_manage_questions(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Test Selected",
                "Please select a test first."
            )

            return

        item = self.tree.item(
            selected[0]
        )

        values = item.get(
            "values",
            ()
        )

        if not values:

            messagebox.showerror(
                "Error",
                "Could not determine the selected test."
            )

            return

        test_id = values[0]

        # -----------------------------------------------------
        # Clear current content
        # -----------------------------------------------------

        self.clear_content()

        # -----------------------------------------------------
        # Open question assignment screen
        # -----------------------------------------------------

        from admin.test_questions import TestQuestionsScreen

        TestQuestionsScreen(
            self.content_frame,
            self.user,
            test_id
        )

    # =========================================================
    # CLEAR CONTENT
    # =========================================================

    def clear_content(self):

        for widget in self.root.winfo_children():

            widget.destroy()

        # Re-create content frame

        self.content_frame = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        self.content_frame.pack(
            fill="both",
            expand=True
        )