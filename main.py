"""
File: main.py
Owner: Member 5 (Desktop GUI Shell & User Interaction)

Purpose:
    Application entry point. Initializes the root Tkinter window and starts
    the main event loop. PyInstaller targets this file to build TinyParser.exe.
"""

import tkinter as tk
from ui.main_window import MainWindow


def main() -> None:
    # TODO (Member 5):
    #   1. Configure window title ("TINY Language Recursive-Descent Parser"),
    #      minimum window size (e.g., 1100x700), and optional window icon.
    #   2. Instantiate MainWindow(root) and start root.mainloop().
    root = tk.Tk()
    root.title("TINY Language Recursive-Descent Parser")
    root.geometry("1100x700")

    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()