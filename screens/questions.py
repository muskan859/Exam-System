import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import create_connection


class QuestionsScreen:

    # ============================================================
    # INITIALIZE
    # ============================================================

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.create_screen()
        self.load_questions()

    # ============================================================
    # CREATE MAIN SCREEN
    # ============================================================

    def create_screen(self):

        # --------------------------------------------------------
        # Main frame
        # --------------------------------------------------------

        self.frame = tk.Frame(
            self.root,
            bg="#F4F6F8"
        )

        self.frame.pack(
            fill="both",
            expand=True
        )

        # ========================================================
        # HEADER
        # ========================================================

        header = tk.Frame(
            self.frame,
            bg="#FFFFFF",
            height=80
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        tk.Label(
            header,
            text="Question Bank",
            bg="#FFFFFF",
            fg="#1F2937",
            font=("Segoe UI", 22, "bold")
        ).pack(
            side="left",
            padx=30
        )

        # Add Question button

        add_button = tk.Button(
            header,
            text="+ ADD QUESTION",
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=10,
            command=self.open_add_question
        )

        add_button.pack(
            side="right",
            padx=30
        )

        # ========================================================
        # CONTENT
        # ========================================================

        content = tk.Frame(
            self.frame,
            bg="#F4F6F8"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        # --------------------------------------------------------
        # Description
        # --------------------------------------------------------

        tk.Label(
            content,
            text="Create and manage examination questions",
            bg="#F4F6F8",
            fg="#6B7280",
            font=("Segoe UI", 11)
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        # ========================================================
        # SEARCH BAR
        # ========================================================

        search_frame = tk.Frame(
            content,
            bg="#FFFFFF",
            highlightbackground="#D1D5DB",
            highlightthickness=1
        )

        search_frame.pack(
            fill="x",
            pady=(0, 15)
        )

        tk.Label(
            search_frame,
            text="Search:",
            bg="#FFFFFF",
            fg="#374151",
            font=("Segoe UI", 10, "bold")
        ).pack(
            side="left",
            padx=(15, 8),
            pady=12
        )

        self.search_var = tk.StringVar()

        search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Segoe UI", 10)
        )

        search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 8),
            pady=10
        )

        search_entry.bind(
            "<Return>",
            lambda event: self.load_questions()
        )

        search_button = tk.Button(
            search_frame,
            text="SEARCH",
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=7,
            command=self.load_questions
        )

        search_button.pack(
            side="left",
            padx=5
        )

        clear_button = tk.Button(
            search_frame,
            text="CLEAR",
            bg="#E5E7EB",
            fg="#111827",
            activebackground="#D1D5DB",
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 9),
            padx=15,
            pady=7,
            command=self.clear_search
        )

        clear_button.pack(
            side="left",
            padx=(0, 15)
        )

        # ========================================================
        # TABLE CARD
        # ========================================================

        table_card = tk.Frame(
            content,
            bg="#FFFFFF",
            highlightbackground="#D1D5DB",
            highlightthickness=1
        )

        table_card.pack(
            fill="both",
            expand=True
        )

        # --------------------------------------------------------
        # Table header
        # --------------------------------------------------------

        table_header = tk.Frame(
            table_card,
            bg="#FFFFFF",
            height=55
        )

        table_header.pack(
            fill="x"
        )

        table_header.pack_propagate(False)

        tk.Label(
            table_header,
            text="Questions",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 13, "bold")
        ).pack(
            side="left",
            padx=20
        )

        refresh_button = tk.Button(
            table_header,
            text="Refresh",
            bg="#E5E7EB",
            fg="#111827",
            activebackground="#D1D5DB",
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 9),
            padx=12,
            pady=5,
            command=self.refresh_questions
        )

        refresh_button.pack(
            side="right",
            padx=20
        )

        # ========================================================
        # TABLE
        # ========================================================

        tree_container = tk.Frame(
            table_card,
            bg="#FFFFFF"
        )

        tree_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        columns = (
            "id",
            "question",
            "type",
            "marks",
            "negative",
            "difficulty",
            "category"
        )

        self.tree = ttk.Treeview(
            tree_container,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # --------------------------------------------------------
        # Headings
        # --------------------------------------------------------

        self.tree.heading(
            "id",
            text="No."
        )

        self.tree.heading(
            "question",
            text="Question"
        )

        self.tree.heading(
            "type",
            text="Type"
        )

        self.tree.heading(
            "marks",
            text="Marks"
        )

        self.tree.heading(
            "negative",
            text="Negative"
        )

        self.tree.heading(
            "difficulty",
            text="Difficulty"
        )

        self.tree.heading(
            "category",
            text="Category"
        )

        # --------------------------------------------------------
        # Column widths
        # --------------------------------------------------------

        self.tree.column(
            "id",
            width=60,
            anchor="center"
        )

        self.tree.column(
            "question",
            width=450,
            anchor="w"
        )

        self.tree.column(
            "type",
            width=100,
            anchor="center"
        )

        self.tree.column(
            "marks",
            width=80,
            anchor="center"
        )

        self.tree.column(
            "negative",
            width=90,
            anchor="center"
        )

        self.tree.column(
            "difficulty",
            width=110,
            anchor="center"
        )

        self.tree.column(
            "category",
            width=150,
            anchor="center"
        )

        # --------------------------------------------------------
        # Scrollbar
        # --------------------------------------------------------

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

        # --------------------------------------------------------
        # Double click = Edit
        # --------------------------------------------------------

        self.tree.bind(
            "<Double-1>",
            self.edit_selected_question
        )

        # --------------------------------------------------------
        # Bottom action buttons
        # --------------------------------------------------------

        action_frame = tk.Frame(
            content,
            bg="#F4F6F8"
        )

        action_frame.pack(
            fill="x",
            pady=(15, 0)
        )

        edit_button = tk.Button(
            action_frame,
            text="EDIT SELECTED",
            bg="#F59E0B",
            fg="white",
            activebackground="#D97706",
            activeforeground="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=9,
            command=self.edit_selected_question
        )

        edit_button.pack(
            side="left"
        )

        delete_button = tk.Button(
            action_frame,
            text="DELETE SELECTED",
            bg="#DC2626",
            fg="white",
            activebackground="#B91C1C",
            activeforeground="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=9,
            command=self.delete_selected_question
        )

        delete_button.pack(
            side="left",
            padx=10
        )

    # ============================================================
    # LOAD QUESTIONS
    # ============================================================

    def load_questions(self):

        if not hasattr(self, "tree"):
            return

        # Clear table

        for item in self.tree.get_children():

            self.tree.delete(item)

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to the database."
            )

            return

        try:

            cursor = connection.cursor()

            search_text = self.search_var.get().strip()

            # ----------------------------------------------------
            # Search
            # ----------------------------------------------------

            if search_text:

                query = """
                    SELECT
                        id,
                        question_text,
                        question_type,
                        marks,
                        negative_marks,
                        difficulty,
                        category
                    FROM questions
                    WHERE
                        question_text LIKE %s
                        OR category LIKE %s
                        OR difficulty LIKE %s
                    ORDER BY id ASC
                """

                search_value = f"%{search_text}%"

                cursor.execute(
                    query,
                    (
                        search_value,
                        search_value,
                        search_value
                    )
                )

            else:

                query = """
                    SELECT
                        id,
                        question_text,
                        question_type,
                        marks,
                        negative_marks,
                        difficulty,
                        category
                    FROM questions
                    ORDER BY id ASC
                """

                cursor.execute(query)

            rows = cursor.fetchall()

            # ----------------------------------------------------
            # Insert rows
            # ----------------------------------------------------
            for display_no, row in enumerate(rows, start=1):
                question_text = row[1]

                if len(question_text) > 80:
                    question_text = question_text[:80] + "..."

                self.tree.insert(
                    "",
                    "end",
                    iid=str(row[0]),
                    values=(
                        display_no,
                        question_text,
                        row[2],
                        row[3],
                        row[4],
                        row[5],
                        row[6] or ""
                    )
                )

            cursor.close()
            connection.close()

        except Exception as error:
         messagebox.showerror(
            "Database Error",
            f"Unable to load questions.\n\n{error}"
        )

        try:
            connection.close()
        except:
            pass

    # ============================================================
    # REFRESH
    # ============================================================

    def refresh_questions(self):

        self.load_questions()

    # ============================================================
    # CLEAR SEARCH
    # ============================================================

    def clear_search(self):

        self.search_var.set("")

        self.load_questions()

    # ============================================================
    # GET SELECTED QUESTION ID
    # ============================================================

    def get_selected_question_id(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a question first."
            )

            return None

        values = self.tree.item(
            selected[0],
            "values"
        )

        return int(selected[0])

    # ============================================================
    # ADD QUESTION
    # ============================================================

    def open_add_question(self):

        self.open_question_form()

    # ============================================================
    # EDIT QUESTION
    # ============================================================

    def edit_selected_question(self, event=None):

        question_id = self.get_selected_question_id()

        if question_id is None:
            return

        self.open_question_form(
            question_id
        )

    # ============================================================
    # QUESTION FORM
    # ============================================================

    def open_question_form(
        self,
        question_id=None
    ):

        is_edit = question_id is not None

        # --------------------------------------------------------
        # Window
        # --------------------------------------------------------

        window = tk.Toplevel(
            self.root
        )

        if is_edit:

            window.title(
                "Edit Question"
            )

        else:

            window.title(
                "Add Question"
            )

        window.geometry(
            "620x760"
        )

        window.minsize(
            520,
            600
        )

        window.configure(
            bg="#F4F6F8"
        )

        # ========================================================
        # SCROLLABLE AREA
        # ========================================================

        canvas = tk.Canvas(
            window,
            bg="#F4F6F8",
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            window,
            orient="vertical",
            command=canvas.yview
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        form_container = tk.Frame(
            canvas,
            bg="#F4F6F8"
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=form_container,
            anchor="nw"
        )

        def resize_form(event):

            canvas.itemconfig(
                canvas_window,
                width=event.width
            )

        canvas.bind(
            "<Configure>",
            resize_form
        )

        def update_scroll(event):

            canvas.configure(
                scrollregion=canvas.bbox("all")
            )

        form_container.bind(
            "<Configure>",
            update_scroll
        )

        # ========================================================
        # TITLE
        # ========================================================

        title_text = (
            "Edit Question"
            if is_edit
            else "Add New Question"
        )

        tk.Label(
            form_container,
            text=title_text,
            bg="#F4F6F8",
            fg="#111827",
            font=("Segoe UI", 20, "bold")
        ).pack(
            pady=(25, 20)
        )

        # ========================================================
        # FORM CARD
        # ========================================================

        form = tk.Frame(
            form_container,
            bg="#FFFFFF",
            highlightbackground="#D1D5DB",
            highlightthickness=1
        )

        form.pack(
            fill="x",
            padx=30,
            pady=(0, 30)
        )

        # ========================================================
        # QUESTION TEXT
        # ========================================================

        tk.Label(
            form,
            text="Question Text",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(25, 5)
        )

        question_text = tk.Text(
            form,
            height=5,
            font=("Segoe UI", 10),
            relief="solid",
            borderwidth=1,
            wrap="word"
        )

        question_text.pack(
            fill="x",
            padx=25
        )

        # ========================================================
        # QUESTION TYPE
        # ========================================================

        tk.Label(
            form,
            text="Question Type",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(15, 5)
        )

        question_type_var = tk.StringVar(
            value="MCQ"
        )

        question_type_combo = ttk.Combobox(
            form,
            textvariable=question_type_var,
            values=(
                "MCQ",
                "TRUE_FALSE"
            ),
            state="readonly"
        )

        question_type_combo.pack(
            fill="x",
            padx=25
        )

        # ========================================================
        # OPTIONS SECTION
        # ========================================================

        options_label = tk.Label(
            form,
            text="Answer Options",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        )

        options_label.pack(
            anchor="w",
            padx=25,
            pady=(20, 5)
        )

        options_frame = tk.Frame(
            form,
            bg="#FFFFFF"
        )

        options_frame.pack(
            fill="x",
            padx=25
        )

        option_vars = {}

        option_entries = {}

        option_labels = [
            "A",
            "B",
            "C",
            "D"
        ]

        for label in option_labels:

            row = tk.Frame(
                options_frame,
                bg="#FFFFFF"
            )

            row.pack(
                fill="x",
                pady=4
            )

            tk.Label(
                row,
                text=f"Option {label}",
                bg="#FFFFFF",
                fg="#374151",
                font=("Segoe UI", 9, "bold"),
                width=10,
                anchor="w"
            ).pack(
                side="left"
            )

            var = tk.StringVar()

            entry = ttk.Entry(
                row,
                textvariable=var
            )

            entry.pack(
                side="left",
                fill="x",
                expand=True
            )

            option_vars[label] = var
            option_entries[label] = entry

        # ========================================================
        # CORRECT ANSWER
        # ========================================================

        tk.Label(
            form,
            text="Correct Answer",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 5)
        )

        correct_answer_var = tk.StringVar(
            value="A"
        )

        correct_combo = ttk.Combobox(
            form,
            textvariable=correct_answer_var,
            values=(
                "A",
                "B",
                "C",
                "D"
            ),
            state="readonly"
        )

        correct_combo.pack(
            fill="x",
            padx=25
        )

        # ========================================================
        # MARKS
        # ========================================================

        tk.Label(
            form,
            text="Marks",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(15, 5)
        )

        marks_var = tk.StringVar(
            value="1"
        )

        ttk.Entry(
            form,
            textvariable=marks_var
        ).pack(
            fill="x",
            padx=25
        )

        # ========================================================
        # NEGATIVE MARKS
        # ========================================================

        tk.Label(
            form,
            text="Negative Marks",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(15, 5)
        )

        negative_marks_var = tk.StringVar(
            value="0"
        )

        ttk.Entry(
            form,
            textvariable=negative_marks_var
        ).pack(
            fill="x",
            padx=25
        )

        # ========================================================
        # DIFFICULTY
        # ========================================================

        tk.Label(
            form,
            text="Difficulty",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(15, 5)
        )

        difficulty_var = tk.StringVar(
            value="MEDIUM"
        )

        difficulty_combo = ttk.Combobox(
            form,
            textvariable=difficulty_var,
            values=(
                "EASY",
                "MEDIUM",
                "HARD"
            ),
            state="readonly"
        )

        difficulty_combo.pack(
            fill="x",
            padx=25
        )

        # ========================================================
        # CATEGORY
        # ========================================================

        tk.Label(
            form,
            text="Category",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w",
            padx=25,
            pady=(15, 5)
        )

        category_var = tk.StringVar()

        ttk.Entry(
            form,
            textvariable=category_var
        ).pack(
            fill="x",
            padx=25
        )

        # ========================================================
        # TRUE / FALSE UI
        # ========================================================

        def update_type_ui(event=None):

            selected_type = question_type_var.get()

            if selected_type == "TRUE_FALSE":

                option_vars["A"].set("True")
                option_vars["B"].set("False")

                option_entries["A"].configure(
                    state="disabled"
                )

                option_entries["B"].configure(
                    state="disabled"
                )

                option_entries["C"].configure(
                    state="disabled"
                )

                option_entries["D"].configure(
                    state="disabled"
                )

                option_vars["C"].set("")
                option_vars["D"].set("")

                correct_combo["values"] = (
                    "A",
                    "B"
                )

                if correct_answer_var.get() not in (
                    "A",
                    "B"
                ):

                    correct_answer_var.set("A")

            else:

                for label in option_labels:

                    option_entries[label].configure(
                        state="normal"
                    )

                correct_combo["values"] = (
                    "A",
                    "B",
                    "C",
                    "D"
                )

        question_type_combo.bind(
            "<<ComboboxSelected>>",
            update_type_ui
        )

        # ========================================================
        # LOAD EXISTING QUESTION FOR EDIT
        # ========================================================

        if is_edit:

            self.load_question_data(
                question_id,
                question_text,
                question_type_var,
                option_vars,
                correct_answer_var,
                marks_var,
                negative_marks_var,
                difficulty_var,
                category_var,
                update_type_ui,
                window
            )

        # ========================================================
        # SAVE BUTTON
        # ========================================================

        save_text = (
            "UPDATE QUESTION"
            if is_edit
            else "SAVE QUESTION"
        )

        save_button = tk.Button(
            form,
            text=save_text,
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=12,
            command=lambda: self.save_question(
                window,
                question_id,
                question_text,
                question_type_var,
                option_vars,
                correct_answer_var,
                marks_var,
                negative_marks_var,
                difficulty_var,
                category_var
            )
        )

        save_button.pack(
            fill="x",
            padx=25,
            pady=(25, 30)
        )

        # ========================================================
        # MOUSE WHEEL
        # ========================================================

        def mouse_wheel(event):

            canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

        canvas.bind(
            "<MouseWheel>",
            mouse_wheel
        )

        question_text.focus_set()

    # ============================================================
    # LOAD QUESTION DATA
    # ============================================================

    def load_question_data(
        self,
        question_id,
        question_text,
        question_type_var,
        option_vars,
        correct_answer_var,
        marks_var,
        negative_marks_var,
        difficulty_var,
        category_var,
        update_type_ui,
        window
    ):

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to the database.",
                parent=window
            )

            window.destroy()

            return

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            # ----------------------------------------------------
            # Question
            # ----------------------------------------------------

            cursor.execute(
                """
                SELECT
                    id,
                    question_text,
                    question_type,
                    marks,
                    negative_marks,
                    difficulty,
                    category
                FROM questions
                WHERE id = %s
                """,
                (question_id,)
            )

            question = cursor.fetchone()

            if not question:

                messagebox.showerror(
                    "Error",
                    "Question could not be found.",
                    parent=window
                )

                cursor.close()
                connection.close()
                window.destroy()

                return

            question_text.insert(
                "1.0",
                question["question_text"]
            )

            question_type_var.set(
                question["question_type"]
            )

            marks_var.set(
                str(question["marks"])
            )

            negative_marks_var.set(
                str(question["negative_marks"])
            )

            difficulty_var.set(
                question["difficulty"]
            )

            category_var.set(
                question["category"] or ""
            )

            # ----------------------------------------------------
            # Options
            # ----------------------------------------------------

            cursor.execute(
                """
                SELECT
                    option_label,
                    option_text,
                    is_correct
                FROM question_options
                WHERE question_id = %s
                ORDER BY option_label
                """,
                (question_id,)
            )

            options = cursor.fetchall()

            for option in options:

                label = option["option_label"]

                if label in option_vars:

                    option_vars[label].set(
                        option["option_text"]
                    )

                if option["is_correct"]:

                    correct_answer_var.set(
                        label
                    )

            cursor.close()
            connection.close()

            # Update True/False UI

            update_type_ui()

        except Exception as error:

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to load question.\n\n{error}",
                parent=window
            )

    # ============================================================
    # SAVE QUESTION
    # ============================================================

    def save_question(
        self,
        window,
        question_id,
        question_text,
        question_type_var,
        option_vars,
        correct_answer_var,
        marks_var,
        negative_marks_var,
        difficulty_var,
        category_var
    ):

        # --------------------------------------------------------
        # Read values
        # --------------------------------------------------------

        text = (
            question_text
            .get("1.0", "end")
            .strip()
        )

        question_type = question_type_var.get()

        correct_answer = (
            correct_answer_var.get()
        )

        difficulty = (
            difficulty_var.get()
        )

        category = (
            category_var.get()
            .strip()
        )

        # --------------------------------------------------------
        # Validate question text
        # --------------------------------------------------------

        if not text:

            messagebox.showerror(
                "Validation Error",
                "Please enter the question text.",
                parent=window
            )

            return

        # --------------------------------------------------------
        # Validate options
        # --------------------------------------------------------

        if question_type == "MCQ":

            for label in (
                "A",
                "B",
                "C",
                "D"
            ):

                if not option_vars[label].get().strip():

                    messagebox.showerror(
                        "Validation Error",
                        f"Please enter Option {label}.",
                        parent=window
                    )

                    return

        else:

            option_vars["A"].set("True")
            option_vars["B"].set("False")

            if correct_answer not in (
                "A",
                "B"
            ):

                messagebox.showerror(
                    "Validation Error",
                    "For True/False questions, select True or False.",
                    parent=window
                )

                return

        # --------------------------------------------------------
        # Validate numeric values
        # --------------------------------------------------------

        try:

            marks = float(
                marks_var.get()
            )

            negative_marks = float(
                negative_marks_var.get()
            )

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Marks and negative marks must be valid numbers.",
                parent=window
            )

            return

        if marks <= 0:

            messagebox.showerror(
                "Validation Error",
                "Marks must be greater than 0.",
                parent=window
            )

            return

        if negative_marks < 0:

            messagebox.showerror(
                "Validation Error",
                "Negative marks cannot be negative.",
                parent=window
            )

            return

        # ========================================================
        # DATABASE
        # ========================================================

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to the database.",
                parent=window
            )

            return

        try:

            cursor = connection.cursor()

            # ====================================================
            # ADD NEW QUESTION
            # ====================================================

            if question_id is None:

                query = """
                    INSERT INTO questions
                    (
                        question_text,
                        question_type,
                        marks,
                        negative_marks,
                        difficulty,
                        category
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                """

                cursor.execute(
                    query,
                    (
                        text,
                        question_type,
                        marks,
                        negative_marks,
                        difficulty,
                        category
                    )
                )

                new_question_id = cursor.lastrowid

                # ------------------------------------------------
                # Insert options
                # ------------------------------------------------

                option_labels = (
                    ["A", "B"]
                    if question_type == "TRUE_FALSE"
                    else ["A", "B", "C", "D"]
                )

                option_query = """
                    INSERT INTO question_options
                    (
                        question_id,
                        option_label,
                        option_text,
                        is_correct
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s
                    )
                """

                for label in option_labels:

                    is_correct = (
                        1
                        if label == correct_answer
                        else 0
                    )

                    cursor.execute(
                        option_query,
                        (
                            new_question_id,
                            label,
                            option_vars[label].get().strip(),
                            is_correct
                        )
                    )

                connection.commit()

                cursor.close()
                connection.close()

                messagebox.showinfo(
                    "Success",
                    "Question created successfully.",
                    parent=window
                )

                window.destroy()

                self.load_questions()

                return

            # ====================================================
            # UPDATE EXISTING QUESTION
            # ====================================================

            update_query = """
                UPDATE questions
                SET
                    question_text = %s,
                    question_type = %s,
                    marks = %s,
                    negative_marks = %s,
                    difficulty = %s,
                    category = %s
                WHERE id = %s
            """

            cursor.execute(
                update_query,
                (
                    text,
                    question_type,
                    marks,
                    negative_marks,
                    difficulty,
                    category,
                    question_id
                )
            )

            # ----------------------------------------------------
            # Existing options
            # ----------------------------------------------------

            cursor.execute(
                """
                SELECT id, option_label
                FROM question_options
                WHERE question_id = %s
                """,
                (question_id,)
            )

            existing_options = cursor.fetchall()

            existing_map = {}

            for option_id, label in existing_options:

                existing_map[label] = option_id

            # ----------------------------------------------------
            # Required options
            # ----------------------------------------------------

            required_labels = (
                ["A", "B"]
                if question_type == "TRUE_FALSE"
                else ["A", "B", "C", "D"]
            )

            # ----------------------------------------------------
            # Update / insert options
            # ----------------------------------------------------

            for label in required_labels:

                option_text = (
                    option_vars[label]
                    .get()
                    .strip()
                )

                is_correct = (
                    1
                    if label == correct_answer
                    else 0
                )

                if label in existing_map:

                    cursor.execute(
                        """
                        UPDATE question_options
                        SET
                            option_text = %s,
                            is_correct = %s
                        WHERE id = %s
                        """,
                        (
                            option_text,
                            is_correct,
                            existing_map[label]
                        )
                    )

                else:

                    cursor.execute(
                        """
                        INSERT INTO question_options
                        (
                            question_id,
                            option_label,
                            option_text,
                            is_correct
                        )
                        VALUES
                        (
                            %s,
                            %s,
                            %s,
                            %s
                        )
                        """,
                        (
                            question_id,
                            label,
                            option_text,
                            is_correct
                        )
                    )

            # ----------------------------------------------------
            # Remove unnecessary options
            # ----------------------------------------------------

            for label, option_id in existing_map.items():

                if label not in required_labels:

                    cursor.execute(
                        """
                        DELETE FROM question_options
                        WHERE id = %s
                        """,
                        (option_id,)
                    )

            connection.commit()

            cursor.close()
            connection.close()

            messagebox.showinfo(
                "Success",
                "Question updated successfully.",
                parent=window
            )

            window.destroy()

            self.load_questions()

        except Exception as error:

            try:
                connection.rollback()
            except:
                pass

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to save question.\n\n{error}",
                parent=window
            )

    # ============================================================
    # DELETE QUESTION
    # ============================================================

    def delete_selected_question(self):

        question_id = self.get_selected_question_id()

        if question_id is None:
            return

        # --------------------------------------------------------
        # Confirmation
        # --------------------------------------------------------

        answer = messagebox.askyesno(
            "Delete Question",
            "Are you sure you want to delete this question?\n\n"
            "This will also remove its answer options.",
            icon="warning"
        )

        if not answer:

            return

        # --------------------------------------------------------
        # Database
        # --------------------------------------------------------

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Could not connect to the database."
            )

            return

        try:

            cursor = connection.cursor()

            # question_options will be deleted automatically
            # because of ON DELETE CASCADE.

            cursor.execute(
                """
                DELETE FROM questions
                WHERE id = %s
                """,
                (question_id,)
            )

            connection.commit()

            cursor.close()
            connection.close()

            messagebox.showinfo(
                "Success",
                "Question deleted successfully."
            )

            self.load_questions()

        except Exception as error:

            try:
                connection.rollback()
            except:
                pass

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Delete Error",
                "Unable to delete this question.\n\n"
                f"{error}\n\n"
                "The question may already be used in an examination."
            )