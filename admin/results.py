import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

from database.connection import create_connection


class ResultsScreen:

    def __init__(self, parent, *args, **kwargs):

        self.parent = parent

        self.build_ui()
        self.load_results()

    # ==========================================================
    # BUILD UI
    # ==========================================================

    def build_ui(self):

        self.main_frame = tk.Frame(
            self.parent,
            bg="#f4f6f8"
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        # ------------------------------------------------------
        # Header
        # ------------------------------------------------------

        header = tk.Frame(
            self.main_frame,
            bg="#f4f6f8"
        )

        header.pack(
            fill="x",
            padx=25,
            pady=(20, 10)
        )

        tk.Label(
            header,
            text="Exam Results",
            font=("Segoe UI", 22, "bold"),
            bg="#f4f6f8",
            fg="#1f2937"
        ).pack(
            side="left"
        )

        refresh_button = tk.Button(
            header,
            text="⟳ Refresh",
            font=("Segoe UI", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.load_results
        )

        refresh_button.pack(
            side="right",
            ipadx=12,
            ipady=6
        )

        # ------------------------------------------------------
        # Filter area
        # ------------------------------------------------------

        filter_frame = tk.Frame(
            self.main_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#d9dee3"
        )

        filter_frame.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

        tk.Label(
            filter_frame,
            text="Search",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            fg="#374151"
        ).pack(
            side="left",
            padx=(15, 8),
            pady=15
        )

        self.search_var = tk.StringVar()

        self.search_entry = tk.Entry(
            filter_frame,
            textvariable=self.search_var,
            font=("Segoe UI", 10),
            relief="solid",
            bd=1,
            width=30
        )

        self.search_entry.pack(
            side="left",
            padx=5,
            ipady=5
        )

        search_button = tk.Button(
            filter_frame,
            text="Search",
            font=("Segoe UI", 9, "bold"),
            bg="#4b5563",
            fg="white",
            activebackground="#374151",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.search_results
        )

        search_button.pack(
            side="left",
            padx=5,
            ipadx=8,
            ipady=5
        )

        clear_button = tk.Button(
            filter_frame,
            text="Clear",
            font=("Segoe UI", 9, "bold"),
            bg="#e5e7eb",
            fg="#374151",
            activebackground="#d1d5db",
            activeforeground="#1f2937",
            relief="flat",
            cursor="hand2",
            command=self.clear_search
        )

        clear_button.pack(
            side="left",
            padx=5,
            ipadx=8,
            ipady=5
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_results()
        )

        # ------------------------------------------------------
        # Summary
        # ------------------------------------------------------

        self.summary_label = tk.Label(
            self.main_frame,
            text="Results: 0",
            font=("Segoe UI", 10, "bold"),
            bg="#f4f6f8",
            fg="#6b7280"
        )

        self.summary_label.pack(
            anchor="w",
            padx=25,
            pady=(0, 8)
        )

        # ------------------------------------------------------
        # Table frame
        # ------------------------------------------------------

        table_frame = tk.Frame(
            self.main_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#d9dee3"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 25)
        )

        # ------------------------------------------------------
        # Scrollbars
        # ------------------------------------------------------

        vertical_scroll = ttk.Scrollbar(
            table_frame,
            orient="vertical"
        )

        horizontal_scroll = ttk.Scrollbar(
            table_frame,
            orient="horizontal"
        )

        columns = (
            "id",
            "student",
            "registration",
            "test",
            "score",
            "percentage",
            "status",
            "started",
            "submitted"
        )

        self.results_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set,
            selectmode="browse"
        )

        vertical_scroll.config(
            command=self.results_table.yview
        )

        horizontal_scroll.config(
            command=self.results_table.xview
        )

        self.results_table.heading(
            "id",
            text="ID"
        )

        self.results_table.heading(
            "student",
            text="Student Name"
        )

        self.results_table.heading(
            "registration",
            text="Registration No."
        )

        self.results_table.heading(
            "test",
            text="Test"
        )

        self.results_table.heading(
            "score",
            text="Score"
        )

        self.results_table.heading(
            "percentage",
            text="Percentage"
        )

        self.results_table.heading(
            "status",
            text="Status"
        )

        self.results_table.heading(
            "started",
            text="Started At"
        )

        self.results_table.heading(
            "submitted",
            text="Submitted At"
        )

        self.results_table.column(
            "id",
            width=60,
            anchor="center"
        )

        self.results_table.column(
            "student",
            width=150
        )

        self.results_table.column(
            "registration",
            width=130
        )

        self.results_table.column(
            "test",
            width=200
        )

        self.results_table.column(
            "score",
            width=90,
            anchor="center"
        )

        self.results_table.column(
            "percentage",
            width=100,
            anchor="center"
        )

        self.results_table.column(
            "status",
            width=120,
            anchor="center"
        )

        self.results_table.column(
            "started",
            width=150
        )

        self.results_table.column(
            "submitted",
            width=150
        )

        self.results_table.pack(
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

        # Double-click result
        self.results_table.bind(
            "<Double-1>",
            self.show_result_details
        )

        # ------------------------------------------------------
        # Table row tags
        # ------------------------------------------------------

        self.results_table.tag_configure(
            "pass",
            foreground="#166534"
        )

        self.results_table.tag_configure(
            "fail",
            foreground="#991b1b"
        )

        self.results_table.tag_configure(
            "submitted",
            foreground="#374151"
        )

    # ==========================================================
    # LOAD RESULTS
    # ==========================================================

    def load_results(self):

        for item in self.results_table.get_children():

            self.results_table.delete(
                item
            )

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Unable to connect to the database."
            )

            return

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            query = """
                SELECT
                    ea.id,
                    s.name AS student_name,
                    s.registration_no,
                    t.title AS test_title,
                    ea.score,
                    ea.total_marks,
                    ea.percentage,
                    ea.status,
                    ea.started_at,
                    ea.submitted_at,
                    t.pass_marks

                FROM exam_attempts ea

                INNER JOIN students s
                    ON ea.student_id = s.id

                INNER JOIN tests t
                    ON ea.test_id = t.id

                ORDER BY ea.id DESC
            """

            cursor.execute(query)

            results = cursor.fetchall()

            cursor.close()
            connection.close()

            self.display_results(
                results
            )

        except mysql.connector.Error as error:

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to load results:\n{error}"
            )

    # ==========================================================
    # DISPLAY RESULTS
    # ==========================================================

    def display_results(self, results):

        for item in self.results_table.get_children():

            self.results_table.delete(
                item
            )

        for result in results:

            score = float(
                result["score"] or 0
            )

            total_marks = float(
                result["total_marks"] or 0
            )

            percentage = float(
                result["percentage"] or 0
            )

            status = result["status"]

            if status in (
                "SUBMITTED",
                "AUTO_SUBMITTED"
            ):

                if score >= float(
                    result["pass_marks"] or 0
                ):

                    tag = "pass"

                else:

                    tag = "fail"

            else:

                tag = "submitted"

            self.results_table.insert(
                "",
                "end",
                values=(
                    result["id"],
                    result["student_name"],
                    result["registration_no"],
                    result["test_title"],
                    f"{score:.2f} / {total_marks:.2f}",
                    f"{percentage:.2f}%",
                    status,
                    result["started_at"] or "-",
                    result["submitted_at"] or "-"
                ),
                tags=(tag,)
            )

        self.summary_label.config(
            text=f"Results: {len(results)}"
        )

    # ==========================================================
    # SEARCH
    # ==========================================================

    def search_results(self):

        search_text = (
            self.search_var
            .get()
            .strip()
            .lower()
        )

        if not search_text:

            self.load_results()

            return

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Unable to connect to the database."
            )

            return

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            query = """
                SELECT
                    ea.id,
                    s.name AS student_name,
                    s.registration_no,
                    t.title AS test_title,
                    ea.score,
                    ea.total_marks,
                    ea.percentage,
                    ea.status,
                    ea.started_at,
                    ea.submitted_at,
                    t.pass_marks

                FROM exam_attempts ea

                INNER JOIN students s
                    ON ea.student_id = s.id

                INNER JOIN tests t
                    ON ea.test_id = t.id

                WHERE
                    LOWER(s.name) LIKE %s
                    OR LOWER(s.registration_no) LIKE %s
                    OR LOWER(t.title) LIKE %s

                ORDER BY ea.id DESC
            """

            search_pattern = (
                f"%{search_text}%"
            )

            cursor.execute(
                query,
                (
                    search_pattern,
                    search_pattern,
                    search_pattern
                )
            )

            results = cursor.fetchall()

            cursor.close()
            connection.close()

            self.display_results(
                results
            )

        except mysql.connector.Error as error:

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Search error:\n{error}"
            )

    # ==========================================================
    # CLEAR SEARCH
    # ==========================================================

    def clear_search(self):

        self.search_var.set("")

        self.load_results()

    # ==========================================================
    # RESULT DETAILS
    # ==========================================================

    def show_result_details(self, event=None):

        selected = (
            self.results_table.selection()
        )

        if not selected:

            return

        item = (
            self.results_table
            .item(selected[0])
        )

        values = item["values"]

        if not values:

            return

        attempt_id = values[0]

        self.show_attempt_details(
            attempt_id
        )

    # ==========================================================
    # ATTEMPT DETAILS
    # ==========================================================

    def show_attempt_details(self, attempt_id):

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Unable to connect to the database."
            )

            return

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            query = """
                SELECT
                    ea.id,
                    s.name AS student_name,
                    s.registration_no,
                    t.title AS test_title,
                    ea.score,
                    ea.total_marks,
                    ea.percentage,
                    ea.status,
                    ea.started_at,
                    ea.submitted_at,
                    t.pass_marks

                FROM exam_attempts ea

                INNER JOIN students s
                    ON ea.student_id = s.id

                INNER JOIN tests t
                    ON ea.test_id = t.id

                WHERE ea.id = %s
                LIMIT 1
            """

            cursor.execute(
                query,
                (attempt_id,)
            )

            result = cursor.fetchone()

            cursor.close()
            connection.close()

            if not result:

                messagebox.showwarning(
                    "Result",
                    "Result record was not found."
                )

                return

            score = float(
                result["score"] or 0
            )

            total_marks = float(
                result["total_marks"] or 0
            )

            percentage = float(
                result["percentage"] or 0
            )

            pass_marks = float(
                result["pass_marks"] or 0
            )

            if score >= pass_marks:

                final_result = "PASS"

            else:

                final_result = "FAIL"

            details = (
                f"Student: {result['student_name']}\n"
                f"Registration No.: {result['registration_no']}\n\n"
                f"Test: {result['test_title']}\n\n"
                f"Score: {score:.2f} / {total_marks:.2f}\n"
                f"Percentage: {percentage:.2f}%\n"
                f"Pass Marks: {pass_marks:.2f}\n"
                f"Result: {final_result}\n\n"
                f"Status: {result['status']}\n"
                f"Started: {result['started_at']}\n"
                f"Submitted: {result['submitted_at'] or '-'}"
            )

            messagebox.showinfo(
                "Result Details",
                details
            )

        except mysql.connector.Error as error:

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to load result details:\n{error}"
            )


Results = ResultsScreen