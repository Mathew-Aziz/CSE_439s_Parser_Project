"""
File: ui/error_dialog.py
Owner: Member 5 (Desktop GUI Shell & User Interaction)

Purpose:
    Provides standardized popup dialogs for Section V Error Handling requirements
    (canceled file dialogs, invalid file paths, malformed token lines, and
    grammar syntax errors).
"""

from tkinter import messagebox


class ErrorDialog:
    """Wrapper around Tkinter messagebox dialogs for consistent user feedback."""

    @staticmethod
    def show_file_error(message: str) -> None:
        """Displays an error popup when file selection, reading, or saving fails."""
        messagebox.showerror("File I/O Error", message)

    @staticmethod
    def show_validation_error(message: str) -> None:
        """Displays an error popup when input token lines are empty or malformed."""
        messagebox.showerror("Token Input Error", message)

    @staticmethod
    def show_syntax_error(message: str) -> None:
        """Displays a warning/error popup when the TINY parser rejects the input."""
        messagebox.showerror("TINY Syntax Error", message)

    @staticmethod
    def show_info(title: str, message: str) -> None:
        """Displays a confirmation message (e.g., after exporting the text tree)."""
        messagebox.showinfo(title, message)