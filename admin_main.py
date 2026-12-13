import tkinter as tk

from screens.login import LoginScreen
from screens.dashboard import DashboardScreen


class AdminApplication:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "LAN Exam System - Admin"
        )

        self.root.geometry(
            "1200x750"
        )

        self.root.minsize(
            1000,
            650
        )

        self.show_login()

    def show_login(self):

        self.clear_window()

        LoginScreen(
            self.root,
            self.login_success
        )

    def login_success(self, user):

        self.clear_window()

        DashboardScreen(
            self.root,
            user
        )

    def clear_window(self):

        for widget in self.root.winfo_children():

            widget.destroy()


def main():

    root = tk.Tk()

    AdminApplication(root)

    root.mainloop()


if __name__ == "__main__":

    main()