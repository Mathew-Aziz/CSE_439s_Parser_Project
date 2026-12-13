from tkinter import messagebox


class ErrorDialog:
    """Wrapper around Tkinter messagebox dialogs for consistent user feedback."""

    @staticmethod
    def show_file_error(message: str) -> None:
        """Displays a user-facing error when a file cannot be read or written."""
        messagebox.showerror("File I/O Error", message)

    @staticmethod
    def show_validation_error(message: str) -> None:
        """Displays a user-facing error when the token stream is malformed."""
        messagebox.showerror("Invalid Token Stream", message)

    @staticmethod
    def show_syntax_error(message: str) -> None:
        """Displays the parser's syntax details when a TINY program is rejected."""
        messagebox.showerror("TINY Syntax Error", message)

    @staticmethod
    def show_info(title: str, message: str) -> None:
        """Displays informational feedback such as export completion."""
        messagebox.showinfo(title, message)