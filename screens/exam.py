import tkinter as tk
from tkinter import messagebox
import mysql.connector

from database.connection import create_connection


class ExamScreen:

    def __init__(self, root, student, test, on_finish):

        self.root = root
        self.student = student
        self.test = test
        self.on_finish = on_finish

        self.questions = []
        self.current_index = 0
        self.selected_answers = {}
        self.attempt_id = None

        # Timer variables
        self.remaining_seconds = (
            int(self.test["duration_minutes"]) * 60
        )

        self.timer_running = False
        self.auto_submitting = False

        self.build_ui()
        self.start_attempt()

    # ==========================================================
    # UI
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
            text=self.test["title"],
            font=("Segoe UI", 18, "bold"),
            bg="#1f2937",
            fg="white"
        ).pack(
            side="left",
            padx=30
        )

        self.timer_label = tk.Label(
            header,
            text="Time Left: 00:00",
            font=("Segoe UI", 13, "bold"),
            bg="#1f2937",
            fg="#fbbf24"
        )

        self.timer_label.pack(
            side="right",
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

        self.main_frame = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=30
        )

        question_header = tk.Frame(
            self.main_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#d9dee3"
        )

        question_header.pack(
            fill="x"
        )

        self.question_number_label = tk.Label(
            question_header,
            text="Question",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg="#1f2937"
        )

        self.question_number_label.pack(
            side="left",
            padx=25,
            pady=18
        )

        self.question_card = tk.Frame(
            self.main_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#d9dee3"
        )

        self.question_card.pack(
            fill="both",
            expand=True,
            pady=15
        )

        self.question_text = tk.Label(
            self.question_card,
            text="Loading question...",
            font=("Segoe UI", 15),
            bg="white",
            fg="#1f2937",
            justify="left",
            anchor="nw",
            wraplength=950
        )

        self.question_text.pack(
            fill="x",
            padx=35,
            pady=(30, 20)
        )

        self.options_frame = tk.Frame(
            self.question_card,
            bg="white"
        )

        self.options_frame.pack(
            fill="x",
            padx=35
        )

        self.selected_option = tk.StringVar()

        navigation = tk.Frame(
            self.main_frame,
            bg="#f4f6f8"
        )

        navigation.pack(
            fill="x"
        )

        self.previous_button = tk.Button(
            navigation,
            text="← Previous",
            font=("Segoe UI", 10, "bold"),
            bg="#6b7280",
            fg="white",
            activebackground="#4b5563",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.previous_question
        )

        self.previous_button.pack(
            side="left",
            ipadx=15,
            ipady=7
        )

        self.next_button = tk.Button(
            navigation,
            text="Next →",
            font=("Segoe UI", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.next_question
        )

        self.next_button.pack(
            side="right",
            ipadx=15,
            ipady=7
        )

        self.submit_button = tk.Button(
            navigation,
            text="SUBMIT TEST",
            font=("Segoe UI", 10, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.submit_exam
        )

        self.submit_button.pack(
            side="right",
            padx=10,
            ipadx=15,
            ipady=7
        )

    # ==========================================================
    # TIMER
    # ==========================================================

    def start_timer(self):

        if self.timer_running:
            return

        self.timer_running = True

        self.update_timer()

    def update_timer(self):

        if not self.timer_running:
            return

        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60

        self.timer_label.config(
            text=f"Time Left: {minutes:02d}:{seconds:02d}"
        )

        # Time has expired
        if self.remaining_seconds <= 0:

            self.timer_running = False

            self.auto_submit_exam()

            return

        self.remaining_seconds -= 1

        self.root.after(
            1000,
            self.update_timer
        )

    def stop_timer(self):

        self.timer_running = False

    # ==========================================================
    # START ATTEMPT
    # ==========================================================

    def start_attempt(self):

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Unable to connect to the database."
            )

            self.on_finish()
            return

        try:

            cursor = connection.cursor()

            query = """
                INSERT INTO exam_attempts
                (
                    student_id,
                    test_id,
                    started_at,
                    status,
                    score,
                    total_marks
                )
                VALUES
                (
                    %s,
                    %s,
                    NOW(),
                    'IN_PROGRESS',
                    0,
                    %s
                )
            """

            cursor.execute(
                query,
                (
                    self.student["id"],
                    self.test["id"],
                    self.test["total_marks"]
                )
            )

            self.attempt_id = cursor.lastrowid

            connection.commit()

            cursor.close()
            connection.close()

            self.load_questions()

        except mysql.connector.Error as error:

            try:
                connection.rollback()
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to start exam:\n{error}"
            )

            self.on_finish()

    # ==========================================================
    # LOAD QUESTIONS
    # ==========================================================

    def load_questions(self):

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Unable to connect to the database."
            )

            self.on_finish()
            return

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            query = """
                SELECT
                    q.id,
                    q.question_text,
                    q.question_type,
                    q.marks,
                    q.negative_marks,
                    tq.question_order
                FROM test_questions tq
                INNER JOIN questions q
                    ON tq.question_id = q.id
                WHERE tq.test_id = %s
                ORDER BY tq.question_order
            """

            cursor.execute(
                query,
                (self.test["id"],)
            )

            questions = cursor.fetchall()

            for question in questions:

                option_query = """
                    SELECT
                        id,
                        option_label,
                        option_text
                    FROM question_options
                    WHERE question_id = %s
                    ORDER BY option_label
                """

                cursor.execute(
                    option_query,
                    (question["id"],)
                )

                question["options"] = cursor.fetchall()

            cursor.close()
            connection.close()

            self.questions = questions

            if not self.questions:

                messagebox.showwarning(
                    "No Questions",
                    "This test does not have any questions assigned."
                )

                self.on_finish()
                return

            self.show_question()

            # Start timer only after questions load successfully
            self.start_timer()

        except mysql.connector.Error as error:

            try:
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Database Error",
                f"Unable to load questions:\n{error}"
            )

            self.on_finish()

    # ==========================================================
    # DISPLAY QUESTION
    # ==========================================================

    def show_question(self):

        question = self.questions[
            self.current_index
        ]

        total = len(self.questions)

        self.question_number_label.config(
            text=(
                f"Question "
                f"{self.current_index + 1} "
                f"of "
                f"{total}"
            )
        )

        self.question_text.config(
            text=question["question_text"]
        )

        for widget in self.options_frame.winfo_children():

            widget.destroy()

        self.selected_option = tk.StringVar()

        previous_answer = self.selected_answers.get(
            question["id"]
        )

        if previous_answer is not None:

            self.selected_option.set(
                str(previous_answer)
            )

        for option in question["options"]:

            radio = tk.Radiobutton(
                self.options_frame,
                text=(
                    f"{option['option_label']}. "
                    f"{option['option_text']}"
                ),
                variable=self.selected_option,
                value=str(option["id"]),
                font=("Segoe UI", 12),
                bg="white",
                fg="#374151",
                activebackground="white",
                activeforeground="#1f2937",
                selectcolor="white",
                anchor="w",
                justify="left",
                wraplength=900,
                padx=10,
                pady=10,
                command=self.save_current_selection
            )

            radio.pack(
                fill="x",
                pady=3
            )

        if self.current_index == 0:

            self.previous_button.config(
                state="disabled"
            )

        else:

            self.previous_button.config(
                state="normal"
            )

        if self.current_index == total - 1:

            self.next_button.config(
                state="disabled"
            )

        else:

            self.next_button.config(
                state="normal"
            )

    # ==========================================================
    # SAVE ANSWER
    # ==========================================================

    def save_current_selection(self):

        if not self.questions:
            return

        question = self.questions[
            self.current_index
        ]

        selected = self.selected_option.get()

        if selected:

            option_id = int(selected)

            self.selected_answers[
                question["id"]
            ] = option_id

            self.save_answer_to_database(
                question["id"],
                option_id
            )

    def save_answer_to_database(
        self,
        question_id,
        option_id
    ):

        connection = create_connection()

        if not connection:
            return

        try:

            cursor = connection.cursor()

            check_query = """
                SELECT id
                FROM student_answers
                WHERE attempt_id = %s
                  AND question_id = %s
                LIMIT 1
            """

            cursor.execute(
                check_query,
                (
                    self.attempt_id,
                    question_id
                )
            )

            existing = cursor.fetchone()

            if existing:

                update_query = """
                    UPDATE student_answers
                    SET
                        selected_option_id = %s,
                        answered_at = NOW()
                    WHERE id = %s
                """

                cursor.execute(
                    update_query,
                    (
                        option_id,
                        existing[0]
                    )
                )

            else:

                insert_query = """
                    INSERT INTO student_answers
                    (
                        attempt_id,
                        question_id,
                        selected_option_id,
                        answered_at
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        NOW()
                    )
                """

                cursor.execute(
                    insert_query,
                    (
                        self.attempt_id,
                        question_id,
                        option_id
                    )
                )

            connection.commit()

            cursor.close()
            connection.close()

        except mysql.connector.Error as error:

            try:
                connection.rollback()
                connection.close()
            except:
                pass

            print(
                "Answer save error:",
                error
            )

    # ==========================================================
    # NAVIGATION
    # ==========================================================

    def next_question(self):

        self.save_current_selection()

        if self.current_index < len(self.questions) - 1:

            self.current_index += 1

            self.show_question()

    def previous_question(self):

        self.save_current_selection()

        if self.current_index > 0:

            self.current_index -= 1

            self.show_question()

    # ==========================================================
    # CALCULATE RESULT
    # ==========================================================

    def calculate_result(self):

        connection = create_connection()

        if not connection:

            messagebox.showerror(
                "Database Error",
                "Unable to connect to the database."
            )

            return None

        try:

            cursor = connection.cursor(
                dictionary=True
            )

            query = """
                SELECT
                    sa.id,
                    sa.question_id,
                    sa.selected_option_id,
                    q.marks,
                    q.negative_marks,
                    qo.is_correct
                FROM student_answers sa

                INNER JOIN questions q
                    ON sa.question_id = q.id

                LEFT JOIN question_options qo
                    ON sa.selected_option_id = qo.id

                WHERE sa.attempt_id = %s
            """

            cursor.execute(
                query,
                (self.attempt_id,)
            )

            answers = cursor.fetchall()

            correct = 0
            wrong = 0
            score = 0

            for answer in answers:

                if answer["is_correct"]:

                    correct += 1

                    marks = float(
                        answer["marks"] or 0
                    )

                    score += marks

                    update_query = """
                        UPDATE student_answers
                        SET
                            is_correct = TRUE,
                            marks_obtained = %s
                        WHERE id = %s
                    """

                    cursor.execute(
                        update_query,
                        (
                            marks,
                            answer["id"]
                        )
                    )

                else:

                    wrong += 1

                    negative_marks = float(
                        answer["negative_marks"] or 0
                    )

                    score -= negative_marks

                    update_query = """
                        UPDATE student_answers
                        SET
                            is_correct = FALSE,
                            marks_obtained = %s
                        WHERE id = %s
                    """

                    cursor.execute(
                        update_query,
                        (
                            -negative_marks,
                            answer["id"]
                        )
                    )

            total_questions = len(
                self.questions
            )

            answered = len(
                answers
            )

            unanswered = (
                total_questions - answered
            )

            total_marks = float(
                self.test["total_marks"] or 0
            )

            if total_marks > 0:

                percentage = (
                    score / total_marks
                ) * 100

            else:

                percentage = 0

            pass_marks = float(
                self.test["pass_marks"] or 0
            )

            passed = score >= pass_marks

            update_attempt = """
                UPDATE exam_attempts
                SET
                    submitted_at = NOW(),
                    status = 'SUBMITTED',
                    score = %s,
                    total_marks = %s,
                    percentage = %s
                WHERE id = %s
            """

            cursor.execute(
                update_attempt,
                (
                    score,
                    total_marks,
                    percentage,
                    self.attempt_id
                )
            )

            connection.commit()

            cursor.close()
            connection.close()

            return {
                "total_questions": total_questions,
                "correct": correct,
                "wrong": wrong,
                "unanswered": unanswered,
                "score": score,
                "total_marks": total_marks,
                "percentage": percentage,
                "passed": passed
            }

        except mysql.connector.Error as error:

            try:
                connection.rollback()
                connection.close()
            except:
                pass

            messagebox.showerror(
                "Result Error",
                f"Unable to calculate result:\n{error}"
            )

            return None

    # ==========================================================
    # MANUAL SUBMIT
    # ==========================================================

    def submit_exam(self):

        if self.auto_submitting:
            return

        self.save_current_selection()

        result = messagebox.askyesno(
            "Submit Test",
            "Are you sure you want to submit the test?\n\n"
            "You will not be able to change your answers after submission."
        )

        if not result:
            return

        self.stop_timer()

        result_data = self.calculate_result()

        if result_data is None:
            return

        self.show_result(
            result_data
        )

    # ==========================================================
    # AUTOMATIC SUBMIT
    # ==========================================================

    def auto_submit_exam(self):

        if self.auto_submitting:
            return

        self.auto_submitting = True

        self.save_current_selection()

        messagebox.showinfo(
            "Time Up",
            "The exam time has expired.\n\n"
            "Your test will now be submitted automatically."
        )

        result_data = self.calculate_result()

        if result_data is None:
            self.auto_submitting = False
            return

        self.show_result(
            result_data
        )

    # ==========================================================
    # RESULT SCREEN
    # ==========================================================

    def show_result(self, result_data):

        self.stop_timer()

        for widget in self.root.winfo_children():

            widget.destroy()

        from screens.result import ResultScreen

        def back_to_dashboard():

            for widget in self.root.winfo_children():

                widget.destroy()

            self.on_finish()

        ResultScreen(
            self.root,
            self.student,
            self.test,
            result_data,
            back_to_dashboard
        )