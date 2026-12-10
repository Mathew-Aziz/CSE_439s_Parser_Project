"""
File: ui/main_window.py
Owner: Member 5 (Desktop GUI Shell & User Interaction)

Purpose:
    Main application controller and split-pane window. Connects:
      FileHandler & TokenStreamLoader (Member 3)
        -> StatementParser (Members 1 & 2)
        -> TreeLayoutEngine (Member 4)
        -> TreeCanvas (Member 6)
"""

import tkinter as tk
from tkinter import filedialog
from io_handler.file_handler import FileHandler, FileIOError
from io_handler.token_loader import TokenStreamLoader, TokenValidationError
from layout.tree_layout_engine import TreeLayoutEngine
from parser.statement_parser import StatementParser
from ui.control_panel import ControlPanel
from ui.error_dialog import ErrorDialog
from ui.tree_canvas import TreeCanvas


class MainWindow:
    """Orchestrates GUI layout and user interaction workflows."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self._last_text_tree: str = ""

        # Split-pane layout: Left = ControlPanel, Right = TreeCanvas
        paned = tk.PanedWindow(root, orient="horizontal", sashrelief="raised", sashwidth=5)
        paned.pack(fill="both", expand=True)

        self.control_panel = ControlPanel(
            paned,
            on_load_file=self.handle_load_file,
            on_parse=self.handle_parse,
            on_clear=self.handle_clear,
            on_export_text=self.handle_export_text,
        )
        self.tree_canvas = TreeCanvas(paned)

        paned.add(self.control_panel, minsize=320)
        paned.add(self.tree_canvas, minsize=650)

    def handle_load_file(self) -> None:
        """
        TODO (Member 5):
            1. Open `filedialog.askopenfilename(title="Select TINY Token File", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])`.
            2. Pass the returned path to `FileHandler.read_text_file(file_path)`.
               (Note: If the user cancels/presses OK with no file, `FileHandler` will
               raise `FileIOError` per Section V Error Handling.)
            3. On success: populate `self.control_panel.set_input_text(content)` and
               reset status/canvas.
            4. On `FileIOError`: call `ErrorDialog.show_file_error(str(exc))` and
               mark status `REJECTED`.
        """
        raise NotImplementedError("TODO (Member 5): Implement MainWindow.handle_load_file")

    def handle_parse(self) -> None:
        """
        TODO (Member 5):
            1. Read raw text from `self.control_panel.get_input_text()`.
            2. Convert to tokens via `tokens = TokenStreamLoader.load_from_text(raw_text)`.
               - Catch `TokenValidationError` -> clear canvas, set status REJECTED,
                 and call `ErrorDialog.show_validation_error(str(exc))`.
            3. Parse tokens via `result = StatementParser(tokens).parse()`.
            4. If `not result.is_accepted` or `result.root is None`:
               - Clear canvas, save `self._last_text_tree = ""`, set status REJECTED,
                 and call `ErrorDialog.show_syntax_error(result.error_message or "Syntax Error")`.
            5. If `result.is_accepted`:
               - Save `self._last_text_tree = result.text_tree`.
               - Compute layout: `layout = TreeLayoutEngine.compute(result.root)`.
               - Render tree: `self.tree_canvas.render_layout(layout)`.
               - Set status ACCEPTED ("Valid TINY program.").
        """
        raise NotImplementedError("TODO (Member 5): Implement MainWindow.handle_parse")

    def handle_clear(self) -> None:
        """Clears input editor, syntax tree canvas, and status banner."""
        self._last_text_tree = ""
        self.control_panel.set_input_text("")
        self.control_panel.reset_status()
        self.tree_canvas.clear()

    def handle_export_text(self) -> None:
        """
        Exports the indented text tree representation (Output Requirement #3).

        TODO (Member 5):
            1. If `not self._last_text_tree`, show a file/info error telling the user
               to parse a valid TINY program first.
            2. Open `filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])`.
            3. Write `self._last_text_tree` via `FileHandler.write_text_file(path, self._last_text_tree)`
               and catch `FileIOError` with `ErrorDialog.show_file_error`.
        """
        raise NotImplementedError("TODO (Member 5): Implement MainWindow.handle_export_text")