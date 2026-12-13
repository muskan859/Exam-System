import tkinter as tk
from tkinter import ttk

from database.connection import authenticate_user

from utils.styles import (
    PRIMARY_COLOR,
    BACKGROUND_COLOR,
    CARD_COLOR,
    TEXT_COLOR,
    SECONDARY_TEXT
)


class LoginScreen:

    def __init__(self, root, on_login_success):

        self.root = root
        self.on_login_success = on_login_success

        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()

        self.create_screen()


    # ========================================================
    # CREATE LOGIN SCREEN
    # ========================================================

    def create_screen(self):

        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.configure(
            background=BACKGROUND_COLOR
        )

        # ----------------------------------------------------
        # Main Container
        # ----------------------------------------------------

        container = tk.Frame(
            self.root,
            background=BACKGROUND_COLOR
        )

        container.pack(
            fill="both",
            expand=True
        )

        # ----------------------------------------------------
        # Login Card
        # ----------------------------------------------------

        card = tk.Frame(
            container,
            background=CARD_COLOR,
            highlightbackground="#D1D5DB",
            highlightthickness=1
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            width=430,
            height=480
        )

        # ----------------------------------------------------
        # Branding
        # ----------------------------------------------------

        logo = tk.Label(
            card,
            text="ZILLIONSOFTECH",
            background=CARD_COLOR,
            foreground=PRIMARY_COLOR,
            font=("Segoe UI", 22, "bold")
        )

        logo.pack(
            pady=(45, 5)
        )

        subtitle = tk.Label(
            card,
            text="EXAMINATION SYSTEM",
            background=CARD_COLOR,
            foreground=SECONDARY_TEXT,
            font=("Segoe UI", 10)
        )

        subtitle.pack(
            pady=(0, 30)
        )

        # ----------------------------------------------------
        # Login Title
        # ----------------------------------------------------

        login_title = tk.Label(
            card,
            text="Administrator Login",
            background=CARD_COLOR,
            foreground=TEXT_COLOR,
            font=("Segoe UI", 16, "bold")
        )

        login_title.pack(
            pady=(0, 25)
        )

        # ----------------------------------------------------
        # Username
        # ----------------------------------------------------

        username_label = tk.Label(
            card,
            text="Username",
            background=CARD_COLOR,
            foreground=TEXT_COLOR,
            font=("Segoe UI", 10, "bold")
        )

        username_label.pack(
            anchor="w",
            padx=55
        )

        username_entry = ttk.Entry(
            card,
            textvariable=self.username_var,
            width=35
        )

        username_entry.pack(
            padx=55,
            fill="x",
            pady=(5, 15)
        )

        # ----------------------------------------------------
        # Password
        # ----------------------------------------------------

        password_label = tk.Label(
            card,
            text="Password",
            background=CARD_COLOR,
            foreground=TEXT_COLOR,
            font=("Segoe UI", 10, "bold")
        )

        password_label.pack(
            anchor="w",
            padx=55
        )

        password_entry = ttk.Entry(
            card,
            textvariable=self.password_var,
            show="*",
            width=35
        )

        password_entry.pack(
            padx=55,
            fill="x",
            pady=(5, 20)
        )

        # ----------------------------------------------------
        # Login Button
        # ----------------------------------------------------

        login_button = ttk.Button(
            card,
            text="LOGIN",
            style="Primary.TButton",
            command=self.login
        )

        login_button.pack(
            padx=55,
            fill="x",
            pady=(5, 15)
        )

        # ----------------------------------------------------
        # Status Message
        # ----------------------------------------------------

        self.status_label = tk.Label(
            card,
            text="",
            background=CARD_COLOR,
            foreground="#C00000",
            font=("Segoe UI", 9)
        )

        self.status_label.pack(
            pady=5
        )

        # ----------------------------------------------------
        # Footer
        # ----------------------------------------------------

        footer = tk.Label(
            card,
            text="Secure Examination Management System",
            background=CARD_COLOR,
            foreground=SECONDARY_TEXT,
            font=("Segoe UI", 8)
        )

        footer.pack(
            side="bottom",
            pady=20
        )

        # Focus username
        username_entry.focus_set()

        # Press Enter to login
        self.root.bind(
            "<Return>",
            lambda event: self.login()
        )


    # ========================================================
    # LOGIN
    # ========================================================

    def login(self):

        username = self.username_var.get().strip()
        password = self.password_var.get()

        print("Login button clicked")
        print("Username entered:", username)

        if not username:

            self.show_error(
                "Please enter username."
            )

            return

        if not password:

            self.show_error(
                "Please enter password."
            )

            return

        print("Calling authenticate_user()...")

        user = authenticate_user(
            username,
            password
        )

        print(
            "Authentication result:",
            user
        )

        if not user:

            self.show_error(
                "Invalid username or password."
            )

            return

        if not user["is_active"]:

            self.show_error(
                "This account is inactive."
            )

            return

        if user["role"] != "ADMIN":

            self.show_error(
                "You do not have administrator access."
            )

            return

        print("Login successful!")
        print("Opening dashboard...")

        self.on_login_success(
            user
        )


    # ========================================================
    # ERROR MESSAGE
    # ========================================================

    def show_error(self, message):

        self.status_label.config(
            text=message
        )