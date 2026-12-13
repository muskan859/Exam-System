import tkinter as tk
from tkinter import messagebox
import mysql.connector

from database.connection import create_connection


class StudentLoginScreen:

    def __init__(self, root, on_login_success):

        self.root = root
        self.on_login_success = on_login_success

        self.build_ui()

    # =========================================================
    # UI
    # =========================================================

    def build_ui(self):

        self.root.configure(
            bg="#f4f6f8"
        )

        main_frame = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        main_frame.pack(
            fill="both",
            expand=True
        )

        # -----------------------------------------------------
        # Login Card
        # -----------------------------------------------------

        card = tk.Frame(
            main_frame,
            bg="white",
            bd=0,
            highlightthickness=1,
            highlightbackground="#d9dee3"
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            width=450,
            height=430
        )

        # -----------------------------------------------------
        # Title
        # -----------------------------------------------------

        tk.Label(
            card,
            text="LAN EXAM SYSTEM",
            font=("Segoe UI", 22, "bold"),
            bg="white",
            fg="#1f2937"
        ).pack(
            pady=(40, 5)
        )

        tk.Label(
            card,
            text="Student Portal",
            font=("Segoe UI", 12),
            bg="white",
            fg="#6b7280"
        ).pack(
            pady=(0, 30)
        )

        # -----------------------------------------------------
        # Registration Number
        # -----------------------------------------------------

        tk.Label(
            card,
            text="Registration Number",
            font=("Segoe UI", 10, "bold"),
            bg="white",
            fg="#374151"
        ).pack(
            anchor="w",
            padx=50
        )

        self.registration_entry = tk.Entry(
            card,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )

        self.registration_entry.pack(
            fill="x",
            padx=50,
            pady=(8, 20),
            ipady=7
        )

        self.registration_entry.focus()

        # -----------------------------------------------------
        # Login Button
        # -----------------------------------------------------

        login_button = tk.Button(
            card,
            text="LOGIN",
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.login
        )

        login_button.pack(
            fill="x",
            padx=50,
            pady=(10, 15),
            ipady=8
        )

        # -----------------------------------------------------
        # Information
        # -----------------------------------------------------

        tk.Label(
            card,
            text="Enter the registration number provided by your examiner.",
            font=("Segoe UI", 9),
            bg="white",
            fg="#6b7280",
            wraplength=340
        ).pack(
            pady=10
        )

        # Enter key
        self.registration_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

    # =========================================================
    # LOGIN
    # =========================================================

    def login(self):

        registration_no = self.registration_entry.get().strip()

        if not registration_no:

            messagebox.showwarning(
                "Required",
                "Please enter your registration number."
            )

            self.registration_entry.focus()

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
                    id,
                    registration_no,
                    name,
                    email,
                    phone,
                    is_active
                FROM students
                WHERE registration_no = %s
                LIMIT 1
            """

            cursor.execute(
                query,
                (registration_no,)
            )

            student = cursor.fetchone()

            cursor.close()
            connection.close()

            if not student:

                messagebox.showerror(
                    "Login Failed",
                    "Registration number not found."
                )

                return

            if not student["is_active"]:

                messagebox.showwarning(
                    "Account Inactive",
                    "This student account is currently inactive."
                )

                return

            # Login successful

            self.on_login_success(student)

        except mysql.connector.Error as error:

            messagebox.showerror(
                "Database Error",
                f"Database error:\n{error}"
            )

            try:
                connection.close()
            except:
                pass