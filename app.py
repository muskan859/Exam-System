import tkinter as tk
from tkinter import messagebox

import mysql.connector

from config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def create_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )


# --------------------------------------------------
# GLOBAL VARIABLES
# --------------------------------------------------

student_id = None
student_name = None
registration_no = None

questions = []
current_question = 0
selected_answers = {}


# --------------------------------------------------
# LOGIN WINDOW
# --------------------------------------------------

def login_window():

    global student_id
    global student_name
    global registration_no

    login = tk.Tk()

    login.title("ZillionSoftech Online Exam")
    login.geometry("500x350")
    login.resizable(False, False)

    title = tk.Label(
        login,
        text="ZillionSoftech Online Examination",
        font=("Arial", 18, "bold")
    )

    title.pack(pady=30)

    tk.Label(
        login,
        text="Registration Number",
        font=("Arial", 12)
    ).pack()

    registration_entry = tk.Entry(
        login,
        font=("Arial", 12),
        width=30
    )

    registration_entry.pack(pady=10)

    tk.Label(
        login,
        text="Student Name",
        font=("Arial", 12)
    ).pack()

    name_entry = tk.Entry(
        login,
        font=("Arial", 12),
        width=30
    )

    name_entry.pack(pady=10)

    def start_exam():

        global student_id
        global student_name
        global registration_no

        reg_no = registration_entry.get().strip()
        name = name_entry.get().strip()

        if not reg_no or not name:

            messagebox.showerror(
                "Error",
                "Please enter registration number and name."
            )

            return

        try:

            connection = create_connection()

            cursor = connection.cursor()

            query = """
                INSERT INTO students
                (registration_no, name)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE name = VALUES(name)
            """

            cursor.execute(
                query,
                (reg_no, name)
            )

            connection.commit()

            cursor.execute(
                "SELECT id, name FROM students WHERE registration_no = %s",
                (reg_no,)
            )

            result = cursor.fetchone()

            student_id = result[0]
            student_name = result[1]
            registration_no = reg_no

            cursor.close()
            connection.close()

            login.destroy()

            exam_window()

        except mysql.connector.Error as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

    start_button = tk.Button(
        login,
        text="START TEST",
        font=("Arial", 12, "bold"),
        width=20,
        command=start_exam
    )

    start_button.pack(pady=25)

    login.mainloop()


# --------------------------------------------------
# LOAD QUESTIONS
# --------------------------------------------------

def load_questions():

    global questions

    connection = create_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            id,
            question_text,
            option_a,
            option_b,
            option_c,
            option_d,
            correct_option
        FROM questions
        WHERE test_id = 1
        ORDER BY id
    """

    cursor.execute(query)

    questions = cursor.fetchall()

    cursor.close()
    connection.close()


# --------------------------------------------------
# EXAM WINDOW
# --------------------------------------------------

def exam_window():

    global current_question

    load_questions()

    if not questions:

        messagebox.showerror(
            "Error",
            "No questions available."
        )

        return

    exam = tk.Tk()

    exam.title("Python Basics Test")
    exam.geometry("800x600")
    exam.resizable(False, False)

    question_number = tk.Label(
        exam,
        text="",
        font=("Arial", 14, "bold")
    )

    question_number.pack(pady=20)

    question_text = tk.Label(
        exam,
        text="",
        font=("Arial", 14),
        wraplength=700,
        justify="left"
    )

    question_text.pack(pady=20)

    answer = tk.StringVar()

    options_frame = tk.Frame(exam)

    options_frame.pack(pady=20)

    option_buttons = []

    for value in ["A", "B", "C", "D"]:

        radio = tk.Radiobutton(
            options_frame,
            text="",
            variable=answer,
            value=value,
            font=("Arial", 12),
            anchor="w",
            width=60
        )

        radio.pack(pady=8)

        option_buttons.append(radio)

    navigation_frame = tk.Frame(exam)

    navigation_frame.pack(pady=30)

    def save_current_answer():

        if answer.get():

            selected_answers[current_question] = answer.get()

    def show_question():

        question = questions[current_question]

        question_number.config(
            text=f"Question {current_question + 1} of {len(questions)}"
        )

        question_text.config(
            text=question["question_text"]
        )

        option_buttons[0].config(
            text=f"A. {question['option_a']}"
        )

        option_buttons[1].config(
            text=f"B. {question['option_b']}"
        )

        option_buttons[2].config(
            text=f"C. {question['option_c']}"
        )

        option_buttons[3].config(
            text=f"D. {question['option_d']}"
        )

        answer.set(
            selected_answers.get(current_question, "")
        )

    def next_question():

        global current_question

        save_current_answer()

        if current_question < len(questions) - 1:

            current_question += 1

            show_question()

    def previous_question():

        global current_question

        save_current_answer()

        if current_question > 0:

            current_question -= 1

            show_question()

    def submit_exam():

        save_current_answer()

        score = 0

        for index, question in enumerate(questions):

            selected = selected_answers.get(index)

            if selected == question["correct_option"]:

                score += 1

        try:

            connection = create_connection()

            cursor = connection.cursor()

            query = """
                INSERT INTO attempts
                (student_id, test_id, score)
                VALUES (%s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    student_id,
                    1,
                    score
                )
            )

            connection.commit()

            cursor.close()
            connection.close()

            messagebox.showinfo(
                "Test Submitted",
                f"Test submitted successfully!\n\n"
                f"Student: {student_name}\n"
                f"Score: {score}/{len(questions)}"
            )

            exam.destroy()

        except mysql.connector.Error as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

    previous_button = tk.Button(
        navigation_frame,
        text="Previous",
        width=12,
        command=previous_question
    )

    previous_button.grid(
        row=0,
        column=0,
        padx=10
    )

    next_button = tk.Button(
        navigation_frame,
        text="Next",
        width=12,
        command=next_question
    )

    next_button.grid(
        row=0,
        column=1,
        padx=10
    )

    submit_button = tk.Button(
        navigation_frame,
        text="Submit Test",
        width=12,
        command=submit_exam
    )

    submit_button.grid(
        row=0,
        column=2,
        padx=10
    )

    show_question()

    exam.mainloop()


# --------------------------------------------------
# START APPLICATION
# --------------------------------------------------

login_window()