import tkinter as tk
from tkinter import filedialog

from io_handler.file_handler import FileHandler, FileIOError
from io_handler.token_loader import TokenStreamLoader, TokenValidationError
from layout.tree_layout_engine import TreeLayoutEngine
from models.layout_node import TreeLayoutResult
from models.parse_result import ParseResult
from parser.statement_parser import StatementParser
from ui.control_panel import ControlPanel
from ui.error_dialog import ErrorDialog
from ui.tree_canvas import TreeCanvas


class MainWindow:
    """Orchestrates GUI layout and user interaction workflows."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self._last_text_tree: str = ""
        self._last_parse_result: ParseResult | None = None
        self._last_layout: TreeLayoutResult | None = None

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
        self.control_panel.token_text.bind("<<Modified>>", self._handle_input_modified)

    def handle_load_file(self) -> None:
        file_path = filedialog.askopenfilename(
            title="Select TINY Token File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
        )
        if not file_path:
            return

        self._invalidate_parse_result()
        try:
            content = FileHandler.read_text_file(file_path)
        except FileIOError as error:
            message = str(error)
            self.control_panel.set_status(False, message)
            ErrorDialog.show_file_error(message)
            return

        self.control_panel.set_input_text(content)
        self.control_panel.reset_status()

    def handle_parse(self) -> None:
        self._invalidate_parse_result()
        self.control_panel.reset_status()

        raw_text = self.control_panel.get_input_text()
        try:
            tokens = TokenStreamLoader.load_from_text(raw_text)
        except TokenValidationError as error:
            message = str(error)
            self.control_panel.set_status(False, message)
            ErrorDialog.show_validation_error(message)
            return

        result = StatementParser(tokens).parse()
        if not result.is_accepted or result.root is None:
            message = result.error_message or "The input is not a valid TINY program."
            self.control_panel.set_status(False, message)
            ErrorDialog.show_syntax_error(message)
            return

        layout = TreeLayoutEngine.compute(result.root)
        self._last_parse_result = result
        self._last_layout = layout
        self._last_text_tree = result.text_tree

        try:
            self.tree_canvas.render_layout(layout)
        except NotImplementedError:
            self.control_panel.set_status(
                True,
                "Valid TINY program. Tree rendering is not implemented yet; export is available.",
            )
            return

        self.control_panel.set_status(True, "Valid TINY program.")

    def handle_clear(self) -> None:
        """Clears input editor, syntax tree canvas, and status banner."""
        self._invalidate_parse_result()
        self.control_panel.set_input_text("")
        self.control_panel.reset_status()

    def handle_export_text(self) -> None:
        """Exports the indented text representation of the last successful parse."""
        if not self._last_text_tree:
            ErrorDialog.show_info(
                "Nothing to Export",
                "Parse a valid TINY program before exporting its syntax tree.",
            )
            return

        file_path = filedialog.asksaveasfilename(
            title="Export Syntax Tree",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")],
        )
        if not file_path:
            return

        try:
            FileHandler.write_text_file(file_path, self._last_text_tree)
        except FileIOError as error:
            message = str(error)
            ErrorDialog.show_file_error(message)
            return

        ErrorDialog.show_info("Export Complete", f"Syntax tree exported to:\n{file_path}")

    def _invalidate_parse_result(self) -> None:
        """Drops parse data and the drawing whenever its source input is no longer current."""
        self._last_text_tree = ""
        self._last_parse_result = None
        self._last_layout = None
        self.tree_canvas.clear()

    def _handle_input_modified(self, _event: tk.Event) -> None:
        if (
            _event.widget is not self.control_panel.token_text
            or not self.control_panel.token_text.edit_modified()
        ):
            return
        self.control_panel.token_text.edit_modified(False)
        self._invalidate_parse_result()
        self.control_panel.reset_status()
