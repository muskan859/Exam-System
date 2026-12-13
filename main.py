import tkinter as tk

from screens.stu_login import StudentLoginScreen
from screens.stu_dashboard import StudentDashboardScreen


class StudentApplication:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "LAN Exam System - Student"
        )

        self.root.geometry(
            "1200x750"
        )

        self.root.minsize(
            1000,
            650
        )

        self.show_login()

    # =========================================================
    # LOGIN
    # =========================================================

    def show_login(self):

        self.clear_window()

        StudentLoginScreen(
            self.root,
            self.login_success
        )

    # =========================================================
    # LOGIN SUCCESS
    # =========================================================

    def login_success(self, student):

        self.clear_window()

        StudentDashboardScreen(
            self.root,
            student,
            self.show_login
        )

    # =========================================================
    # CLEAR
    # =========================================================

    def clear_window(self):

        for widget in self.root.winfo_children():

            widget.destroy()


def main():

    root = tk.Tk()

    StudentApplication(root)

    root.mainloop()


if __name__ == "__main__":

    main()