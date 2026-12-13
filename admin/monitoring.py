import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime
import mysql.connector

from database.connection import create_connection


class MonitoringScreen:

    def __init__(self, parent, user):

        self.parent = parent
        self.user = user

        self.create_ui()
        self.load_attempts()

    # ============================================================
    # UI
    # ============================================================

    def create_ui(self):

        self.main_frame = tk.Frame(
            self.parent,
            bg="#F4F6F8"
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        # --------------------------------------------------------
        # Header
        # --------------------------------------------------------

        header = tk.Frame(
            self.main_frame,
            bg="white",
            height=80
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        tk.Label(
            header,
            text="Live Monitoring",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 22, "bold")
        ).pack(
            side="left",
            padx=30
        )

        refresh_button = tk.Button(
            header,
            text="REFRESH",
            font=("Segoe UI", 10, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.load_attempts
        )

        refresh_button.pack(
            side="right",
            padx=30,
            ipadx=15,
            ipady=7
        )

        # --------------------------------------------------------
        # Information
        # --------------------------------------------------------

        info_frame = tk.Frame(
            self.main_frame,
            bg="#F4F6F8"
        )

        info_frame.pack(
            fill="x",
            padx=30,
            pady=(20, 10)
        )

        tk.Label(
            info_frame,
            text="Currently Active Exams",
            bg="#F4F6F8",
            fg="#111827",
            font=("Segoe UI", 16, "bold")
        ).pack(
            side="left"
        )

        self.status_label = tk.Label(
            info_frame,
            text="",
            bg="#F4F6F8",
            fg="#6B7280",
            font=("Segoe UI", 10)
        )

        self.status_label.pack(
            side="right"
        )

        # --------------------------------------------------------
        # Table Frame
        # --------------------------------------------------------

        table_frame = tk.Frame(
            self.main_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#D9DEE3"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(5, 30)
        )

        # --------------------------------------------------------
        # Scrollbars
        # --------------------------------------------------------

        vertical_scrollbar = tk.Scrollbar(
            table_frame,
            orient="vertical"
        )

        horizontal_scrollbar = tk.Scrollbar(
            table_frame,
            orient="horizontal"
        )

        vertical_scrollbar.pack(
            side="right",
            fill="y"
        )

        horizontal_scrollbar.pack(
            side="bottom",
            fill="x"
        )

        # --------------------------------------------------------
        # Treeview
        # --------------------------------------------------------

        columns = (
            "student",
            "registration",
            "test",
            "status",
            "started",
            "submitted",
            "score"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )

        vertical_scrollbar.config(
            command=self.tree.yview
        )

        horizontal_scrollbar.config(
            command=self.tree.xview
        )

        self.tree.heading(
            "student",
            text="Student"
        )

        self.tree.heading(
            "registration",
            text="Registration No."
        )

        self.tree.heading(
            "test",
            text="Test"
        )

        self.tree.heading(
            "status",
            text="Status"
        )

        self.tree.heading(
            "started",
            text="Started At"
        )

        self.tree.heading(
            "submitted",
            text="Submitted At"
        )

        self.tree.heading(
            "score",
            text="Score"
        )

        self.tree.column(
            "student",
            width=180
        )

        self.tree.column(
            "registration",
            width=140
        )

        self.tree.column(
            "test",
            width=220
        )

        self.tree.column(
            "status",
            width=130
        )

        self.tree.column(
            "started",
            width=170
        )

        self.tree.column(
            "submitted",
            width=170
        )

        self.tree.column(
            "score",
            width=100
        )

        self.tree.pack(
            fill="both",
            expand=True
        )

        # --------------------------------------------------------
        # Row colors
        # --------------------------------------------------------

        self.tree.tag_configure(
            "in_progress",
            background="#FEF3C7"
        )

        self.tree.tag_configure(
            "submitted",
            background="#DCFCE7"
        )

        self.tree.tag_configure(
            "auto_submitted",
            background="#FEE2E2"
        )

        self.tree.tag_configure(
            "not_started",
            background="#F3F4F6"
        )

    # ============================================================
    # LOAD ATTEMPTS
    # ============================================================

    def load_attempts(self):

        for item in self.tree.get_children():

            self.tree.delete(item)

        connection = create_connection()

        if not connection:

            self.status_label.config(
                text="Database connection failed.",
                fg="#DC2626"
            )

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
                    ea.status,
                    ea.started_at,
                    ea.submitted_at,
                    ea.score

                FROM exam_attempts ea

                INNER JOIN students s
                    ON s.id = ea.student_id

                INNER JOIN tests t
                    ON t.id = ea.test_id

                ORDER BY
                    CASE
                        WHEN ea.status = 'IN_PROGRESS'
                        THEN 1
                        WHEN ea.status = 'NOT_STARTED'
                        THEN 2
                        WHEN ea.status = 'SUBMITTED'
                        THEN 3
                        WHEN ea.status = 'AUTO_SUBMITTED'
                        THEN 4
                        ELSE 5
                    END,

                    ea.started_at DESC
            """

            cursor.execute(query)

            attempts = cursor.fetchall()

            cursor.close()
            connection.close()

            active_count = 0

            for attempt in attempts:

                status = attempt["status"]

                if status == "IN_PROGRESS":

                    active_count += 1

                started_at = (
                    self.format_datetime(
                        attempt["started_at"]
                    )
                )

                submitted_at = (
                    self.format_datetime(
                        attempt["submitted_at"]
                    )
                )

                score = attempt["score"]

                if score is None:
                    score_text = "-"
                else:
                    score_text = f"{float(score):.2f}"

                if status == "IN_PROGRESS":

                    tag = "in_progress"

                elif status == "SUBMITTED":

                    tag = "submitted"

                elif status == "AUTO_SUBMITTED":

                    tag = "auto_submitted"

                else:

                    tag = "not_started"

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        attempt["student_name"],
                        attempt["registration_no"],
                        attempt["test_title"],
                        status,
                        started_at,
                        submitted_at,
                        score_text
                    ),
                    tags=(tag,)
                )

            self.status_label.config(
                text=f"Active Exams: {active_count}    |    "
                     f"Total Attempts: {len(attempts)}",
                fg="#6B7280"
            )

            if not attempts:

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        "No exam attempts found",
                        "",
                        "",
                        "",
                        "",
                        "",
                        ""
                    )
                )

        except mysql.connector.Error as error:

            try:
                connection.close()
            except:
                pass

            self.status_label.config(
                text="Unable to load monitoring data.",
                fg="#DC2626"
            )

            messagebox.showerror(
                "Database Error",
                f"Unable to load monitoring data:\n\n{error}"
            )

    # ============================================================
    # FORMAT DATETIME
    # ============================================================

    def format_datetime(self, value):

        if not value:
            return "-"

        if isinstance(value, datetime):

            return value.strftime(
                "%d-%m-%Y %H:%M:%S"
            )

        return str(value)


Monitoring = MonitoringScreen