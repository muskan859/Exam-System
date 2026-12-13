import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import create_connection


class TestQuestionsScreen:

    def __init__(self, root, user, test_id):

        self.root = root
        self.user = user
        self.test_id = test_id

        self.all_questions = []
        self.assigned_questions = []

        self.build_ui()
        self.load_test()
        self.load_questions()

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

        self.title_label = tk.Label(
            header,
            text="Test Question Assignment",
            font=("Segoe UI", 20, "bold"),
            fg="white",
            bg="#1f2937"
        )

        self.title_label.pack(
            side="left",
            padx=25
        )

        # -----------------------------------------------------
        # Test information
        # -----------------------------------------------------

        info_frame = tk.Frame(
            self.main_frame,
            bg="white",
            bd=1,
            relief="solid"
        )

        info_frame.pack(
            fill="x",
            padx=20,
            pady=(20, 10)
        )

        self.test_info_label = tk.Label(
            info_frame,
            text="Loading test...",
            font=("Segoe UI", 12, "bold"),
            bg="white",
            fg="#374151"
        )

        self.test_info_label.pack(
            anchor="w",
            padx=15,
            pady=12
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
            pady=5
        )

        tk.Label(
            search_frame,
            text="Search Questions:",
            font=("Segoe UI", 10, "bold"),
            bg="#f4f6f8"
        ).pack(
            side="left"
        )

        self.search_var = tk.StringVar()

        search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            width=45
        )

        search_entry.pack(
            side="left",
            padx=10
        )

        search_entry.bind(
            "<KeyRelease>",
            lambda event: self.filter_questions()
        )

        ttk.Button(
            search_frame,
            text="CLEAR",
            command=self.clear_search
        ).pack(
            side="left"
        )

        # -----------------------------------------------------
        # Question panels
        # -----------------------------------------------------

        content_frame = tk.Frame(
            self.main_frame,
            bg="#f4f6f8"
        )

        content_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # =====================================================
        # AVAILABLE QUESTIONS
        # =====================================================

        available_frame = tk.LabelFrame(
            content_frame,
            text=" Available Questions ",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        available_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 8)
        )

        self.available_tree = ttk.Treeview(
            available_frame,
            columns=(
                "id",
                "question",
                "type",
                "marks",
                "difficulty"
            ),
            show="headings",
            selectmode="extended"
        )

        self.available_tree.heading(
            "id",
            text="ID"
        )

        self.available_tree.heading(
            "question",
            text="Question"
        )

        self.available_tree.heading(
            "type",
            text="Type"
        )

        self.available_tree.heading(
            "marks",
            text="Marks"
        )

        self.available_tree.heading(
            "difficulty",
            text="Difficulty"
        )

        self.available_tree.column(
            "id",
            width=55,
            anchor="center"
        )

        self.available_tree.column(
            "question",
            width=400
        )

        self.available_tree.column(
            "type",
            width=90,
            anchor="center"
        )

        self.available_tree.column(
            "marks",
            width=70,
            anchor="center"
        )

        self.available_tree.column(
            "difficulty",
            width=100,
            anchor="center"
        )

        available_scroll = ttk.Scrollbar(
            available_frame,
            orient="vertical",
            command=self.available_tree.yview
        )

        self.available_tree.configure(
            yscrollcommand=available_scroll.set
        )

        self.available_tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        available_scroll.pack(
            side="right",
            fill="y"
        )

        self.available_tree.bind(
            "<Double-1>",
            lambda event: self.add_questions()
        )

        # =====================================================
        # MIDDLE BUTTONS
        # =====================================================

        middle_frame = tk.Frame(
            content_frame,
            bg="#f4f6f8",
            width=130
        )

        middle_frame.pack(
            side="left",
            fill="y",
            padx=8
        )

        middle_frame.pack_propagate(False)

        tk.Label(
            middle_frame,
            text="ASSIGN",
            font=("Segoe UI", 10, "bold"),
            bg="#f4f6f8",
            fg="#374151"
        ).pack(
            pady=(80, 15)
        )

        ttk.Button(
            middle_frame,
            text="ADD  →",
            command=self.add_questions
        ).pack(
            fill="x",
            pady=5
        )

        ttk.Button(
            middle_frame,
            text="←  REMOVE",
            command=self.remove_questions
        ).pack(
            fill="x",
            pady=5
        )

        # =====================================================
        # ASSIGNED QUESTIONS
        # =====================================================

        assigned_frame = tk.LabelFrame(
            content_frame,
            text=" Assigned Questions ",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        assigned_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(8, 0)
        )

        self.assigned_tree = ttk.Treeview(
            assigned_frame,
            columns=(
                "order",
                "id",
                "question",
                "marks",
                "difficulty"
            ),
            show="headings",
            selectmode="extended"
        )

        self.assigned_tree.heading(
            "order",
            text="Order"
        )

        self.assigned_tree.heading(
            "id",
            text="ID"
        )

        self.assigned_tree.heading(
            "question",
            text="Question"
        )

        self.assigned_tree.heading(
            "marks",
            text="Marks"
        )

        self.assigned_tree.heading(
            "difficulty",
            text="Difficulty"
        )

        self.assigned_tree.column(
            "order",
            width=60,
            anchor="center"
        )

        self.assigned_tree.column(
            "id",
            width=55,
            anchor="center"
        )

        self.assigned_tree.column(
            "question",
            width=380
        )

        self.assigned_tree.column(
            "marks",
            width=70,
            anchor="center"
        )

        self.assigned_tree.column(
            "difficulty",
            width=100,
            anchor="center"
        )

        assigned_scroll = ttk.Scrollbar(
            assigned_frame,
            orient="vertical",
            command=self.assigned_tree.yview
        )

        self.assigned_tree.configure(
            yscrollcommand=assigned_scroll.set
        )

        self.assigned_tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        assigned_scroll.pack(
            side="right",
            fill="y"
        )

        self.assigned_tree.bind(
            "<Double-1>",
            lambda event: self.remove_questions()
        )

        # -----------------------------------------------------
        # Move buttons
        # -----------------------------------------------------

        move_frame = tk.Frame(
            assigned_frame,
            bg="white"
        )

        move_frame.pack(
            fill="x",
            pady=(10, 0)
        )

        ttk.Button(
            move_frame,
            text="▲ MOVE UP",
            command=self.move_up
        ).pack(
            side="left",
            padx=5
        )

        ttk.Button(
            move_frame,
            text="▼ MOVE DOWN",
            command=self.move_down
        ).pack(
            side="left",
            padx=5
        )

        # -----------------------------------------------------
        # Bottom
        # -----------------------------------------------------

        bottom_frame = tk.Frame(
            self.main_frame,
            bg="#f4f6f8"
        )

        bottom_frame.pack(
            fill="x",
            padx=20,
            pady=(5, 20)
        )

        self.summary_label = tk.Label(
            bottom_frame,
            text="Questions: 0    Total Marks: 0",
            font=("Segoe UI", 11, "bold"),
            bg="#f4f6f8",
            fg="#374151"
        )

        self.summary_label.pack(
            side="left"
        )

        ttk.Button(
            bottom_frame,
            text="SAVE ASSIGNMENT",
            command=self.save_assignment
        ).pack(
            side="right",
            ipadx=20,
            ipady=5
        )

    # =========================================================
    # LOAD TEST
    # =========================================================

    def load_test(self):

        connection = create_connection()

        if not connection:
            messagebox.showerror(
                "Database Error",
                "Could not connect to database."
            )
            return

        try:

            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT
                    id,
                    title,
                    duration_minutes,
                    total_marks,
                    pass_marks,
                    status
                FROM tests
                WHERE id = %s
                """,
                (self.test_id,)
            )

            test = cursor.fetchone()

            if not test:

                messagebox.showerror(
                    "Error",
                    "Test not found."
                )

                return

            self.test_info_label.config(
                text=(
                    f"Test: {test['title']}    |    "
                    f"Duration: {test['duration_minutes']} minutes    |    "
                    f"Status: {test['status']}    |    "
                    f"Pass Marks: {test['pass_marks']}"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not load test.\n\n{error}"
            )

        finally:

            try:
                cursor.close()
                connection.close()
            except:
                pass

    # =========================================================
    # LOAD QUESTIONS
    # =========================================================

    def load_questions(self):

        connection = create_connection()

        if not connection:
            return

        try:

            cursor = connection.cursor(dictionary=True)

            # ---------------------------------------------
            # Load all questions
            # ---------------------------------------------

            cursor.execute(
                """
                SELECT
                    id,
                    question_text,
                    question_type,
                    marks,
                    difficulty
                FROM questions
                ORDER BY id
                """
            )

            self.all_questions = cursor.fetchall()

            # ---------------------------------------------
            # Load assigned questions
            # ---------------------------------------------

            cursor.execute(
                """
                SELECT
                    q.id,
                    q.question_text,
                    q.question_type,
                    q.marks,
                    q.difficulty,
                    tq.question_order
                FROM test_questions tq
                INNER JOIN questions q
                    ON tq.question_id = q.id
                WHERE tq.test_id = %s
                ORDER BY tq.question_order
                """,
                (self.test_id,)
            )

            self.assigned_questions = cursor.fetchall()

            self.refresh_question_lists()

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Could not load questions.\n\n{error}"
            )

        finally:

            try:
                cursor.close()
                connection.close()
            except:
                pass

    # =========================================================
    # REFRESH LISTS
    # =========================================================

    def refresh_question_lists(self):

        # Clear available tree

        for item in self.available_tree.get_children():
            self.available_tree.delete(item)

        # Clear assigned tree

        for item in self.assigned_tree.get_children():
            self.assigned_tree.delete(item)

        # IDs already assigned

        assigned_ids = {
            question["id"]
            for question in self.assigned_questions
        }

        search_text = self.search_var.get().strip().lower()

        # -----------------------------------------------------
        # Available questions
        # -----------------------------------------------------

        for question in self.all_questions:

            if question["id"] in assigned_ids:
                continue

            question_text = question["question_text"]

            if search_text:

                if search_text not in question_text.lower():

                    continue

            self.available_tree.insert(
                "",
                "end",
                iid=str(question["id"]),
                values=(
                    question["id"],
                    question_text,
                    question["question_type"],
                    question["marks"],
                    question["difficulty"]
                )
            )

        # -----------------------------------------------------
        # Assigned questions
        # -----------------------------------------------------

        for index, question in enumerate(
            self.assigned_questions,
            start=1
        ):

            self.assigned_tree.insert(
                "",
                "end",
                iid=str(question["id"]),
                values=(
                    index,
                    question["id"],
                    question["question_text"],
                    question["marks"],
                    question["difficulty"]
                )
            )

        self.update_summary()

    # =========================================================
    # ADD QUESTIONS
    # =========================================================

    def add_questions(self):

        selected = self.available_tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select one or more questions."
            )

            return

        assigned_ids = {
            question["id"]
            for question in self.assigned_questions
        }

        for item_id in selected:

            question_id = int(item_id)

            if question_id in assigned_ids:
                continue

            question = next(
                (
                    q
                    for q in self.all_questions
                    if q["id"] == question_id
                ),
                None
            )

            if question:

                self.assigned_questions.append(
                    question.copy()
                )

                assigned_ids.add(question_id)

        self.refresh_question_lists()

    # =========================================================
    # REMOVE QUESTIONS
    # =========================================================

    def remove_questions(self):

        selected = self.assigned_tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select one or more assigned questions."
            )

            return

        selected_ids = {
            int(item_id)
            for item_id in selected
        }

        self.assigned_questions = [
            question
            for question in self.assigned_questions
            if question["id"] not in selected_ids
        ]

        self.refresh_question_lists()

    # =========================================================
    # MOVE UP
    # =========================================================

    def move_up(self):

        selected = self.assigned_tree.selection()

        if not selected:
            return

        selected_id = int(selected[0])

        index = next(
            (
                i
                for i, question in enumerate(
                    self.assigned_questions
                )
                if question["id"] == selected_id
            ),
            None
        )

        if index is None or index == 0:
            return

        self.assigned_questions[index - 1], \
        self.assigned_questions[index] = \
            self.assigned_questions[index], \
            self.assigned_questions[index - 1]

        self.refresh_question_lists()

        self.assigned_tree.selection_set(
            str(selected_id)
        )

    # =========================================================
    # MOVE DOWN
    # =========================================================

    def move_down(self):

        selected = self.assigned_tree.selection()

        if not selected:
            return

        selected_id = int(selected[0])

        index = next(
            (
                i
                for i, question in enumerate(
                    self.assigned_questions
                )
                if question["id"] == selected_id
            ),
            None
        )

        if index is None:
            return

        if index >= len(self.assigned_questions) - 1:
            return

        self.assigned_questions[index + 1], \
        self.assigned_questions[index] = \
            self.assigned_questions[index], \
            self.assigned_questions[index + 1]

        self.refresh_question_lists()

        self.assigned_tree.selection_set(
            str(selected_id)
        )

    # =========================================================
    # SEARCH
    # =========================================================

    def filter_questions(self):

        self.refresh_question_lists()

    # =========================================================
    # CLEAR SEARCH
    # =========================================================

    def clear_search(self):

        self.search_var.set("")

        self.refresh_question_lists()

    # =========================================================
    # SUMMARY
    # =========================================================

    def update_summary(self):

        total_questions = len(
            self.assigned_questions
        )

        total_marks = sum(
            float(question["marks"])
            for question in self.assigned_questions
        )

        self.summary_label.config(
            text=(
                f"Questions: {total_questions}    "
                f"Total Marks: {total_marks:g}"
            )
        )

    # =========================================================
    # SAVE ASSIGNMENT
    # =========================================================

    def save_assignment(self):

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to database."
            )

            return

        try:

            cursor = connection.cursor()

            # -------------------------------------------------
            # Get test pass marks
            # -------------------------------------------------

            cursor.execute(
                """
                SELECT pass_marks
                FROM tests
                WHERE id = %s
                """,
                (self.test_id,)
            )

            result = cursor.fetchone()

            if not result:

                messagebox.showerror(
                    "Error",
                    "Test not found."
                )

                return

            pass_marks = float(result[0])

            # -------------------------------------------------
            # Calculate totals
            # -------------------------------------------------

            total_questions = len(
                self.assigned_questions
            )

            total_marks = sum(
                float(question["marks"])
                for question in self.assigned_questions
            )

            # -------------------------------------------------
            # Validate pass marks
            # -------------------------------------------------

            if total_questions == 0:

                confirm = messagebox.askyesno(
                    "No Questions",
                    "No questions are assigned.\n\n"
                    "Do you want to save an empty assignment?"
                )

                if not confirm:
                    return

            if pass_marks > total_marks and total_questions > 0:

                messagebox.showwarning(
                    "Invalid Pass Marks",
                    (
                        f"Pass marks ({pass_marks:g}) "
                        f"cannot be greater than total marks "
                        f"({total_marks:g}).\n\n"
                        "Please update the test pass marks."
                    )
                )

                return

            # -------------------------------------------------
            # Start transaction
            # -------------------------------------------------

            connection.start_transaction()

            # Remove old assignment

            cursor.execute(
                """
                DELETE FROM test_questions
                WHERE test_id = %s
                """,
                (self.test_id,)
            )

            # Insert new assignment

            for order, question in enumerate(
                self.assigned_questions,
                start=1
            ):

                cursor.execute(
                    """
                    INSERT INTO test_questions
                    (
                        test_id,
                        question_id,
                        question_order
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s
                    )
                    """,
                    (
                        self.test_id,
                        question["id"],
                        order
                    )
                )

            # -------------------------------------------------
            # Update test totals
            # -------------------------------------------------

            cursor.execute(
                """
                UPDATE tests
                SET
                    total_questions = %s,
                    total_marks = %s
                WHERE id = %s
                """,
                (
                    total_questions,
                    total_marks,
                    self.test_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                (
                    "Questions assigned successfully.\n\n"
                    f"Total Questions: {total_questions}\n"
                    f"Total Marks: {total_marks:g}"
                )
            )

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Save Error",
                f"Could not save assignment.\n\n{error}"
            )

        finally:

            try:
                cursor.close()
                connection.close()
            except:
                pass