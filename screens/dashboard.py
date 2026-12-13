import tkinter as tk
from tkinter import messagebox


class DashboardScreen:

    # ============================================================
    # INITIALIZE
    # ============================================================

    def __init__(self, root, user):

        self.root = root
        self.user = user

        self.create_dashboard()

    # ============================================================
    # CREATE DASHBOARD
    # ============================================================

    def create_dashboard(self):

        # --------------------------------------------------------
        # Clear existing widgets
        # --------------------------------------------------------

        for widget in self.root.winfo_children():
            widget.destroy()

        # --------------------------------------------------------
        # Main background
        # --------------------------------------------------------

        self.main_frame = tk.Frame(
            self.root,
            bg="#F4F6F8"
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        # ========================================================
        # SIDEBAR
        # ========================================================

        self.sidebar = tk.Frame(
            self.main_frame,
            bg="#111827",
            width=240
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        # --------------------------------------------------------
        # Application title
        # --------------------------------------------------------

        tk.Label(
            self.sidebar,
            text="LAN EXAM",
            bg="#111827",
            fg="white",
            font=("Segoe UI", 20, "bold")
        ).pack(
            pady=(30, 5)
        )

        tk.Label(
            self.sidebar,
            text="Examination System",
            bg="#111827",
            fg="#9CA3AF",
            font=("Segoe UI", 9)
        ).pack(
            pady=(0, 30)
        )

        # ========================================================
        # NAVIGATION
        # ========================================================

        self.create_navigation_button(
            "Dashboard",
            self.open_dashboard
        )

        self.create_navigation_button(
            "Test Management",
            self.open_tests
        )

        self.create_navigation_button(
            "Question Bank",
            self.open_questions
        )

        self.create_navigation_button(
            "Students",
            self.open_students
        )

        self.create_navigation_button(
            "Live Monitoring",
            self.open_monitoring
        )

        self.create_navigation_button(
            "Results",
            self.open_results
        )

        # ========================================================
        # USER INFORMATION
        # ========================================================

        user_frame = tk.Frame(
            self.sidebar,
            bg="#1F2937"
        )

        user_frame.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=15
        )

        full_name = self.user.get(
            "full_name",
            "Administrator"
        )

        role = self.user.get(
            "role",
            "ADMIN"
        )

        tk.Label(
            user_frame,
            text=full_name,
            bg="#1F2937",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            padx=12,
            pady=(10, 2)
        )

        tk.Label(
            user_frame,
            text=role,
            bg="#1F2937",
            fg="#9CA3AF",
            font=("Segoe UI", 9),
            anchor="w"
        ).pack(
            fill="x",
            padx=12
        )

        logout_button = tk.Button(
            user_frame,
            text="Logout",
            bg="#374151",
            fg="white",
            activebackground="#4B5563",
            activeforeground="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.logout
        )

        logout_button.pack(
            fill="x",
            padx=10,
            pady=10
        )

        # ========================================================
        # CONTENT AREA
        # ========================================================

        self.content_frame = tk.Frame(
            self.main_frame,
            bg="#F4F6F8"
        )

        self.content_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Show dashboard first

        self.open_dashboard()

    # ============================================================
    # CREATE NAVIGATION BUTTON
    # ============================================================

    def create_navigation_button(
        self,
        text,
        command
    ):

        button = tk.Button(
            self.sidebar,
            text=text,
            bg="#111827",
            fg="#D1D5DB",
            activebackground="#1F2937",
            activeforeground="white",
            font=("Segoe UI", 10),
            relief="flat",
            bd=0,
            anchor="w",
            padx=25,
            pady=13,
            cursor="hand2",
            command=command
        )

        button.pack(
            fill="x"
        )

        return button

    # ============================================================
    # CLEAR CONTENT AREA
    # ============================================================

    def clear_content(self):

        for widget in self.content_frame.winfo_children():

            widget.destroy()

    # ============================================================
    # DASHBOARD HOME
    # ============================================================

    def open_dashboard(self):

        self.clear_content()

        # --------------------------------------------------------
        # Header
        # --------------------------------------------------------

        header = tk.Frame(
            self.content_frame,
            bg="#FFFFFF",
            height=80
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        tk.Label(
            header,
            text="Dashboard",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 22, "bold")
        ).pack(
            side="left",
            padx=30
        )

        # --------------------------------------------------------
        # Content
        # --------------------------------------------------------

        content = tk.Frame(
            self.content_frame,
            bg="#F4F6F8"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=30
        )

        tk.Label(
            content,
            text="Welcome to LAN Examination System",
            bg="#F4F6F8",
            fg="#111827",
            font=("Segoe UI", 18, "bold")
        ).pack(
            anchor="w"
        )

        tk.Label(
            content,
            text="Manage tests, questions, students and examination results.",
            bg="#F4F6F8",
            fg="#6B7280",
            font=("Segoe UI", 10)
        ).pack(
            anchor="w",
            pady=(5, 25)
        )

        # --------------------------------------------------------
        # Statistics cards
        # --------------------------------------------------------

        cards_frame = tk.Frame(
            content,
            bg="#F4F6F8"
        )

        cards_frame.pack(
            fill="x"
        )

        self.create_stat_card(
            cards_frame,
            "Tests",
            "Manage examinations",
            self.open_tests,
            0
        )

        self.create_stat_card(
            cards_frame,
            "Questions",
            "Manage question bank",
            self.open_questions,
            1
        )

        self.create_stat_card(
            cards_frame,
            "Students",
            "Manage students",
            self.open_students,
            2
        )

        self.create_stat_card(
            cards_frame,
            "Results",
            "View examination results",
            self.open_results,
            3
        )

    # ============================================================
    # STATISTICS CARD
    # ============================================================

    def create_stat_card(
        self,
        parent,
        title,
        description,
        command,
        column
    ):

        card = tk.Frame(
            parent,
            bg="#FFFFFF",
            highlightbackground="#D1D5DB",
            highlightthickness=1,
            cursor="hand2"
        )

        card.grid(
            row=0,
            column=column,
            padx=8,
            sticky="nsew"
        )

        parent.grid_columnconfigure(
            column,
            weight=1
        )

        tk.Label(
            card,
            text=title,
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 16, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        tk.Label(
            card,
            text=description,
            bg="#FFFFFF",
            fg="#6B7280",
            font=("Segoe UI", 9)
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 20)
        )

        # Make the whole card clickable

        card.bind(
            "<Button-1>",
            lambda event: command()
        )

    # ============================================================
    # TEST MANAGEMENT
    # ============================================================

    def open_tests(self):

        self.clear_content()

        try:

            from screens.tests import TestsScreen

            TestsScreen(
                self.content_frame,
                self.user
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Unable to open Test Management.\n\n{error}"
            )

    # ============================================================
    # QUESTION BANK
    # ============================================================

    def open_questions(self):

        self.clear_content()

        try:

            from screens.questions import QuestionsScreen

            QuestionsScreen(
                self.content_frame,
                self.user
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Unable to open Question Bank.\n\n{error}"
            )

    # ============================================================
    # STUDENTS
    # ============================================================

    def open_students(self):

        self.clear_content()
        from admin.students import StudentsScreen

        StudentsScreen(
        self.content_frame,
        self.user
    )

        header = tk.Frame(
            self.content_frame,
            bg="#FFFFFF",
            height=80
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        tk.Label(
            header,
            text="Student Management",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 22, "bold")
        ).pack(
            side="left",
            padx=30
        )

        content = tk.Frame(
            self.content_frame,
            bg="#F4F6F8"
        )

        content.pack(
            fill="both",
            expand=True
        )

        tk.Label(
            content,
            text="Student Management",
            bg="#F4F6F8",
            fg="#111827",
            font=("Segoe UI", 18, "bold")
        ).pack(
            pady=(80, 10)
        )

        tk.Label(
            content,
            text="This module will be developed in the next stage.",
            bg="#F4F6F8",
            fg="#6B7280",
            font=("Segoe UI", 11)
        ).pack()

    # ============================================================
    # LIVE MONITORING
    # ============================================================

    def open_monitoring(self):

        self.clear_content()

        try:

            from admin.monitoring import MonitoringScreen

            MonitoringScreen(
                self.content_frame,
                self.user
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Unable to open Live Monitoring.\n\n{error}"
            )

    # ============================================================
    # RESULTS
    # ============================================================

    def open_results(self):

        self.clear_content()

        try:

            from admin.results import ResultsScreen

            ResultsScreen(
                self.content_frame,
                self.user
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                f"Unable to open Results.\n\n{error}"
            )
    # ============================================================
    # LOGOUT
    # ============================================================

    def logout(self):

        answer = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if not answer:

            return

        # --------------------------------------------------------
        # Import login screen
        # --------------------------------------------------------

        try:

            from screens.login import LoginScreen

            # Clear entire root

            for widget in self.root.winfo_children():

                widget.destroy()

            LoginScreen(
                self.root
            )

        except Exception as error:

            messagebox.showerror(
                "Logout Error",
                f"Unable to return to login screen.\n\n{error}"
            )

# Compatibility name used by main.py
Dashboard = DashboardScreen