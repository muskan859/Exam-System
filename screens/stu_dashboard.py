import tkinter as tk
from tkinter import messagebox
import mysql.connector

from database.connection import create_connection


class StudentDashboardScreen:

    def __init__(self, root, student, on_logout):

        self.root = root
        self.student = student
        self.on_logout = on_logout

        self.build_ui()
        self.load_tests()

    # ==========================================================
    # BUILD UI
    # ==========================================================

    def build_ui(self):

        self.root.configure(
            bg="#f4f6f8"
        )

        header = tk.Frame(
            self.root,
            bg="#1f2937",
            height=70
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="LAN EXAM SYSTEM",
            font=("Segoe UI", 18, "bold"),
            bg="#1f2937",
            fg="white"
        ).pack(
            side="left",
            padx=30
        )

        tk.Label(
            header,
            text=self.student["name"],
            font=("Segoe UI", 10),
            bg="#1f2937",
            fg="#d1d5db"
        ).pack(
            side="right",
            padx=20
        )

        logout_button = tk.Button(
            header,
            text="LOGOUT",
            font=("Segoe UI", 10, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.logout
        )

        logout_button.pack(
            side="right",
            padx=(10, 25)
        )

        content = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=30
        )

        tk.Label(
            content,
            text=f"Welcome, {self.student['name']}",
            font=("Segoe UI", 22, "bold"),
            bg="#f4f6f8",
            fg="#1f2937"
        ).pack(
            anchor="w"
        )

        tk.Label(
            content,
            text=(
                f"Registration No: "
                f"{self.student['registration_no']}"
            ),
            font=("Segoe UI", 11),
            bg="#f4f6f8",
            fg="#6b7280"
        ).pack(
            anchor="w",
            pady=(5, 25)
        )

        tk.Label(
            content,
            text="Available Tests",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f8",
            fg="#374151"
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        self.tests_frame = tk.Frame(
            content,
            bg="#f4f6f8"
        )

        self.tests_frame.pack(
            fill="both",
            expand=True
        )

    # ==========================================================
    # LOAD TESTS
    # ==========================================================

    def load_tests(self):

        for widget in self.tests_frame.winfo_children():

            widget.destroy()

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
                    t.id,
                    t.title,
                    t.description,
                    t.duration_minutes,
                    t.total_questions,
                    t.total_marks,
                    t.pass_marks,

                    ea.id AS attempt_id,
                    ea.status AS attempt_status,
                    ea.score AS attempt_score,
                    ea.total_marks AS attempt_total_marks,
                    ea.percentage AS attempt_percentage

                FROM tests t

                LEFT JOIN exam_attempts ea
                    ON ea.test_id = t.id
                    AND ea.student_id = %s
                    AND ea.id = (
                        SELECT MAX(ea2.id)
                        FROM exam_attempts ea2
                        WHERE ea2.test_id = t.id
                          AND ea2.student_id = %s
                    )

                WHERE t.status IN ('PUBLISHED', 'ACTIVE')

                ORDER BY t.id DESC
            """

            cursor.execute(
                query,
                (
                    self.student["id"],
                    self.student["id"]
                )
            )

            tests = cursor.fetchall()

            cursor.close()
            connection.close()

            if not tests:

                tk.Label(
                    self.tests_frame,
                    text="No tests are currently available.",
                    font=("Segoe UI", 12),
                    bg="#f4f6f8",
                    fg="#6b7280"
                ).pack(
                    pady=50
                )

                return

            for test in tests:

                self.create_test_card(
                    test
                )

        except mysql.connector.Error as error:

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to load tests:\n{error}"
            )

    # ==========================================================
    # TEST CARD
    # ==========================================================

    def create_test_card(self, test):

        card = tk.Frame(
            self.tests_frame,
            bg="white",
            bd=0,
            highlightthickness=1,
            highlightbackground="#d9dee3"
        )

        card.pack(
            fill="x",
            pady=8
        )

        info = tk.Frame(
            card,
            bg="white"
        )

        info.pack(
            side="left",
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        tk.Label(
            info,
            text=test["title"],
            font=("Segoe UI", 15, "bold"),
            bg="white",
            fg="#1f2937"
        ).pack(
            anchor="w"
        )

        description = test["description"] or ""

        tk.Label(
            info,
            text=description,
            font=("Segoe UI", 10),
            bg="white",
            fg="#6b7280",
            wraplength=650,
            justify="left"
        ).pack(
            anchor="w",
            pady=(5, 12)
        )

        details = (
            f"Questions: {test['total_questions']}    "
            f"Duration: {test['duration_minutes']} minutes    "
            f"Total Marks: {test['total_marks']}    "
            f"Pass Marks: {test['pass_marks']}"
        )

        tk.Label(
            info,
            text=details,
            font=("Segoe UI", 9, "bold"),
            bg="white",
            fg="#4b5563"
        ).pack(
            anchor="w"
        )

        button_frame = tk.Frame(
            card,
            bg="white"
        )

        button_frame.pack(
            side="right",
            padx=25
        )

        # ------------------------------------------------------
        # No previous attempt
        # ------------------------------------------------------

        if test["attempt_id"] is None:

            start_button = tk.Button(
                button_frame,
                text="START TEST",
                font=("Segoe UI", 10, "bold"),
                bg="#2563eb",
                fg="white",
                activebackground="#1d4ed8",
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                width=14,
                command=lambda t=test: self.start_test(t)
            )

            start_button.pack(
                ipady=8
            )

            return

        # ------------------------------------------------------
        # Previous attempt exists
        # ------------------------------------------------------

        attempt_status = test["attempt_status"]

        if attempt_status == "SUBMITTED":

            status_frame = tk.Frame(
                button_frame,
                bg="white"
            )

            status_frame.pack()

            tk.Label(
                status_frame,
                text="COMPLETED",
                font=("Segoe UI", 10, "bold"),
                bg="#dcfce7",
                fg="#166534",
                width=14
            ).pack(
                pady=(0, 8),
                ipady=6
            )

            score = float(
                test["attempt_score"] or 0
            )

            total_marks = float(
                test["attempt_total_marks"]
                or test["total_marks"]
                or 0
            )

            percentage = float(
                test["attempt_percentage"] or 0
            )

            tk.Label(
                status_frame,
                text=f"Score: {score:.2f} / {total_marks:.2f}",
                font=("Segoe UI", 9, "bold"),
                bg="white",
                fg="#374151"
            ).pack(
                pady=2
            )

            tk.Label(
                status_frame,
                text=f"{percentage:.2f}%",
                font=("Segoe UI", 10),
                bg="white",
                fg="#6b7280"
            ).pack(
                pady=(0, 8)
            )

            view_button = tk.Button(
                status_frame,
                text="VIEW RESULT",
                font=("Segoe UI", 9, "bold"),
                bg="#4b5563",
                fg="white",
                activebackground="#374151",
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                width=14,
                command=lambda t=test: self.view_result(t)
            )

            view_button.pack(
                ipady=6
            )

        elif attempt_status == "IN_PROGRESS":

            tk.Label(
                button_frame,
                text="IN PROGRESS",
                font=("Segoe UI", 10, "bold"),
                bg="#fef3c7",
                fg="#92400e",
                width=14
            ).pack(
                ipady=6
            )

            tk.Label(
                button_frame,
                text="Already started",
                font=("Segoe UI", 9),
                bg="white",
                fg="#6b7280"
            ).pack(
                pady=(7, 0)
            )

        else:

            tk.Label(
                button_frame,
                text="ALREADY ATTEMPTED",
                font=("Segoe UI", 9, "bold"),
                bg="#f3f4f6",
                fg="#374151",
                width=16
            ).pack(
                ipady=6
            )

    # ==========================================================
    # START TEST
    # ==========================================================

    def start_test(self, test):

        result = messagebox.askyesno(
            "Start Test",
            f"Are you ready to start?\n\n"
            f"{test['title']}\n\n"
            f"Duration: {test['duration_minutes']} minutes\n"
            f"Questions: {test['total_questions']}\n"
            f"Total Marks: {test['total_marks']}\n\n"
            f"Do you want to continue?"
        )

        if not result:

            return

        for widget in self.root.winfo_children():

            widget.destroy()

        from screens.exam import ExamScreen

        def finish_exam():

            for widget in self.root.winfo_children():

                widget.destroy()

            StudentDashboardScreen(
                self.root,
                self.student,
                self.on_logout
            )

        ExamScreen(
            self.root,
            self.student,
            test,
            finish_exam
        )

    # ==========================================================
    # VIEW SAVED RESULT
    # ==========================================================

    def view_result(self, test):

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

            # Find latest submitted attempt
            attempt_query = """
                SELECT
                    id,
                    score,
                    total_marks,
                    percentage,
                    status
                FROM exam_attempts
                WHERE student_id = %s
                  AND test_id = %s
                  AND status IN ('SUBMITTED', 'AUTO_SUBMITTED')
                ORDER BY id DESC
                LIMIT 1
            """

            cursor.execute(
                attempt_query,
                (
                    self.student["id"],
                    test["id"]
                )
            )

            attempt = cursor.fetchone()

            if not attempt:

                cursor.close()
                connection.close()

                messagebox.showinfo(
                    "Result",
                    "No submitted result was found."
                )

                return

            # Get answer statistics
            stats_query = """
                SELECT
                    COUNT(*) AS answered,
                    SUM(
                        CASE
                            WHEN is_correct = TRUE
                            THEN 1
                            ELSE 0
                        END
                    ) AS correct,
                    SUM(
                        CASE
                            WHEN is_correct = FALSE
                            THEN 1
                            ELSE 0
                        END
                    ) AS wrong
                FROM student_answers
                WHERE attempt_id = %s
            """

            cursor.execute(
                stats_query,
                (attempt["id"],)
            )

            stats = cursor.fetchone()

            cursor.close()
            connection.close()

            answered = int(
                stats["answered"] or 0
            )

            correct = int(
                stats["correct"] or 0
            )

            wrong = int(
                stats["wrong"] or 0
            )

            total_questions = int(
                test["total_questions"] or 0
            )

            unanswered = (
                total_questions - answered
            )

            score = float(
                attempt["score"] or 0
            )

            total_marks = float(
                attempt["total_marks"] or 0
            )

            percentage = float(
                attempt["percentage"] or 0
            )

            pass_marks = float(
                test["pass_marks"] or 0
            )

            passed = score >= pass_marks

            result_data = {
                "total_questions": total_questions,
                "correct": correct,
                "wrong": wrong,
                "unanswered": unanswered,
                "score": score,
                "total_marks": total_marks,
                "percentage": percentage,
                "passed": passed
            }

            for widget in self.root.winfo_children():

                widget.destroy()

            from screens.result import ResultScreen

            def back_to_dashboard():

                for widget in self.root.winfo_children():

                    widget.destroy()

                StudentDashboardScreen(
                    self.root,
                    self.student,
                    self.on_logout
                )

            ResultScreen(
                self.root,
                self.student,
                test,
                result_data,
                back_to_dashboard
            )

        except mysql.connector.Error as error:

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to load result:\n{error}"
            )

    # ==========================================================
    # LOGOUT
    # ==========================================================

    def logout(self):

        result = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if not result:

            return

        self.on_logout()


StudentDashboard = StudentDashboardScreen