"""
File: io_handler/file_handler.py
Owner: Member 3 (Token Ingestion, File I/O & Input Validation)

Purpose:
    Safe file-system I/O wrapper for loading token files and exporting text trees.
    Enforces all Section V Error Handling requirements (canceled file selection,
    invalid/missing paths, empty files, and OS read/write errors).
"""

from pathlib import Path


class FileIOError(Exception):
    """Raised when file selection, reading, or writing fails."""


class FileHandler:
    """Provides validated read/write operations for the desktop GUI."""

    @staticmethod
    def read_text_file(file_path: str) -> str:
        if file_path is None or not file_path.strip():
            raise FileIOError("No file selected.")

        path = Path(file_path)
        if not path.exists() or not path.is_file():
            raise FileIOError(f"File not found: {file_path}")

        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            raise FileIOError("Selected file is not a valid UTF-8 text file.")
        except OSError as error:
            raise FileIOError(f"Cannot read file: {error}")

        if not content.strip():
            raise FileIOError("Selected file is empty.")
        return content

    @staticmethod
    def write_text_file(file_path: str, content: str) -> None:
        if file_path is None or not file_path.strip():
            raise FileIOError("No output path selected.")

        try:
            Path(file_path).write_text(content, encoding="utf-8")
        except OSError as error:
            raise FileIOError(f"Cannot write file: {error}")