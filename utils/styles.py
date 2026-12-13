import tkinter as tk
from tkinter import ttk


# ============================================================
# APPLICATION COLORS
# ============================================================

PRIMARY_COLOR = "#1F4E78"
SECONDARY_COLOR = "#2F75B5"
ACCENT_COLOR = "#70AD47"

BACKGROUND_COLOR = "#F4F6F8"
CARD_COLOR = "#FFFFFF"

TEXT_COLOR = "#1F2937"
SECONDARY_TEXT = "#6B7280"

BORDER_COLOR = "#D1D5DB"

DANGER_COLOR = "#C00000"
WARNING_COLOR = "#F4B183"


# ============================================================
# APPLICATION FONT
# ============================================================

FONT_FAMILY = "Segoe UI"


# ============================================================
# CONFIGURE APPLICATION STYLE
# ============================================================

def configure_styles(root):

    style = ttk.Style(root)

    # Use Windows-friendly theme
    try:
        style.theme_use("vista")
    except tk.TclError:
        pass

    # --------------------------------------------------------
    # General
    # --------------------------------------------------------

    style.configure(
        ".",
        font=(FONT_FAMILY, 10)
    )

    # --------------------------------------------------------
    # Main Application
    # --------------------------------------------------------

    style.configure(
        "App.TFrame",
        background=BACKGROUND_COLOR
    )

    # --------------------------------------------------------
    # Sidebar
    # --------------------------------------------------------

    style.configure(
        "Sidebar.TFrame",
        background=PRIMARY_COLOR
    )

    # --------------------------------------------------------
    # Header
    # --------------------------------------------------------

    style.configure(
        "Header.TFrame",
        background=CARD_COLOR
    )

    # --------------------------------------------------------
    # Title
    # --------------------------------------------------------

    style.configure(
        "Title.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=(FONT_FAMILY, 20, "bold")
    )

    # --------------------------------------------------------
    # Subtitle
    # --------------------------------------------------------

    style.configure(
        "Subtitle.TLabel",
        background=CARD_COLOR,
        foreground=SECONDARY_TEXT,
        font=(FONT_FAMILY, 10)
    )

    # --------------------------------------------------------
    # Sidebar Title
    # --------------------------------------------------------

    style.configure(
        "SidebarTitle.TLabel",
        background=PRIMARY_COLOR,
        foreground="white",
        font=(FONT_FAMILY, 15, "bold")
    )

    # --------------------------------------------------------
    # Sidebar Buttons
    # --------------------------------------------------------

    style.configure(
        "Sidebar.TButton",
        background=PRIMARY_COLOR,
        foreground="white",
        font=(FONT_FAMILY, 10),
        borderwidth=0,
        padding=(15, 10)
    )

    style.map(
        "Sidebar.TButton",
        background=[
            ("active", SECONDARY_COLOR)
        ]
    )

    # --------------------------------------------------------
    # Dashboard Cards
    # --------------------------------------------------------

    style.configure(
        "Card.TFrame",
        background=CARD_COLOR,
        relief="flat"
    )

    style.configure(
        "CardTitle.TLabel",
        background=CARD_COLOR,
        foreground=SECONDARY_TEXT,
        font=(FONT_FAMILY, 10)
    )

    style.configure(
        "CardValue.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=(FONT_FAMILY, 22, "bold")
    )

    # --------------------------------------------------------
    # Primary Button
    # --------------------------------------------------------

    style.configure(
        "Primary.TButton",
        font=(FONT_FAMILY, 10, "bold"),
        padding=(15, 8)
    )

    # --------------------------------------------------------
    # Danger Button
    # --------------------------------------------------------

    style.configure(
        "Danger.TButton",
        font=(FONT_FAMILY, 10, "bold"),
        padding=(15, 8)
    )

    # --------------------------------------------------------
    # Entry
    # --------------------------------------------------------

    style.configure(
        "TEntry",
        padding=8
    )

    # --------------------------------------------------------
    # Combobox
    # --------------------------------------------------------

    style.configure(
        "TCombobox",
        padding=6
    )

    # --------------------------------------------------------
    # Treeview
    # --------------------------------------------------------

    style.configure(
        "Treeview",
        rowheight=30,
        font=(FONT_FAMILY, 10)
    )

    style.configure(
        "Treeview.Heading",
        font=(FONT_FAMILY, 10, "bold")
    )