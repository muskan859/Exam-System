import tkinter as tk


class ResultScreen:

    def __init__(self, root, student, test, result_data, on_done):

        self.root = root
        self.student = student
        self.test = test
        self.result_data = result_data
        self.on_done = on_done

        self.build_ui()

    # =========================================================
    # BUILD UI
    # =========================================================

    def build_ui(self):

        self.root.configure(
            bg="#f4f6f8"
        )

        # -----------------------------------------------------
        # Header
        # -----------------------------------------------------

        header = tk.Frame(
            self.root,
            bg="#1f2937",
            height=70
        )

        header.pack(
            fill="x"
        )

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
            text="EXAM RESULT",
            font=("Segoe UI", 11, "bold"),
            bg="#1f2937",
            fg="#d1d5db"
        ).pack(
            side="right",
            padx=30
        )

        # -----------------------------------------------------
        # Main area
        # -----------------------------------------------------

        main = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        main.pack(
            fill="both",
            expand=True
        )

        # -----------------------------------------------------
        # Result card
        # -----------------------------------------------------

        card = tk.Frame(
            main,
            bg="white",
            highlightthickness=1,
            highlightbackground="#d9dee3"
        )

        card.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            width=700,
            height=560
        )

        # -----------------------------------------------------
        # Title
        # -----------------------------------------------------

        tk.Label(
            card,
            text="Exam Completed",
            font=("Segoe UI", 24, "bold"),
            bg="white",
            fg="#1f2937"
        ).pack(
            pady=(35, 5)
        )

        tk.Label(
            card,
            text=self.test["title"],
            font=("Segoe UI", 13),
            bg="white",
            fg="#6b7280"
        ).pack(
            pady=(0, 25)
        )

        # -----------------------------------------------------
        # Student
        # -----------------------------------------------------

        student_frame = tk.Frame(
            card,
            bg="#f8fafc"
        )

        student_frame.pack(
            fill="x",
            padx=45,
            pady=5
        )

        tk.Label(
            student_frame,
            text="Student",
            font=("Segoe UI", 10),
            bg="#f8fafc",
            fg="#6b7280"
        ).pack(
            side="left",
            padx=15,
            pady=12
        )

        tk.Label(
            student_frame,
            text=self.student["name"],
            font=("Segoe UI", 10, "bold"),
            bg="#f8fafc",
            fg="#1f2937"
        ).pack(
            side="right",
            padx=15
        )

        # -----------------------------------------------------
        # Statistics
        # -----------------------------------------------------

        stats = tk.Frame(
            card,
            bg="white"
        )

        stats.pack(
            fill="x",
            padx=45,
            pady=20
        )

        self.create_stat(
            stats,
            "Questions",
            self.result_data["total_questions"]
        )

        self.create_stat(
            stats,
            "Correct",
            self.result_data["correct"]
        )

        self.create_stat(
            stats,
            "Wrong",
            self.result_data["wrong"]
        )

        self.create_stat(
            stats,
            "Unanswered",
            self.result_data["unanswered"]
        )

        # -----------------------------------------------------
        # Score
        # -----------------------------------------------------

        tk.Label(
            card,
            text=(
                f"Score: "
                f"{self.result_data['score']:.2f} / "
                f"{self.result_data['total_marks']:.2f}"
            ),
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#1f2937"
        ).pack(
            pady=(5, 5)
        )

        tk.Label(
            card,
            text=(
                f"Percentage: "
                f"{self.result_data['percentage']:.2f}%"
            ),
            font=("Segoe UI", 13),
            bg="white",
            fg="#4b5563"
        ).pack(
            pady=5
        )

        # -----------------------------------------------------
        # Pass / Fail
        # -----------------------------------------------------

        passed = self.result_data["passed"]

        result_text = "PASS" if passed else "FAIL"

        result_bg = "#dcfce7" if passed else "#fee2e2"
        result_fg = "#166534" if passed else "#991b1b"

        result_label = tk.Label(
            card,
            text=result_text,
            font=("Segoe UI", 16, "bold"),
            bg=result_bg,
            fg=result_fg,
            width=15
        )

        result_label.pack(
            pady=15,
            ipady=5
        )

        # -----------------------------------------------------
        # Done Button
        # -----------------------------------------------------

        tk.Button(
            card,
            text="BACK TO DASHBOARD",
            font=("Segoe UI", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.on_done
        ).pack(
            ipadx=20,
            ipady=8,
            pady=10
        )

    # =========================================================
    # STAT BOX
    # =========================================================

    def create_stat(self, parent, title, value):

        frame = tk.Frame(
            parent,
            bg="#f8fafc",
            highlightthickness=1,
            highlightbackground="#e5e7eb"
        )

        frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=4
        )

        tk.Label(
            frame,
            text=str(value),
            font=("Segoe UI", 17, "bold"),
            bg="#f8fafc",
            fg="#1f2937"
        ).pack(
            pady=(12, 2)
        )

        tk.Label(
            frame,
            text=title,
            font=("Segoe UI", 9),
            bg="#f8fafc",
            fg="#6b7280"
        ).pack(
            pady=(0, 12)
        )


Result = ResultScreen