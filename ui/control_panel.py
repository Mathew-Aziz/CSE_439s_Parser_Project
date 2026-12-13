import tkinter as tk
from typing import Callable


class ControlPanel(tk.Frame):
    """Left control pane for token input and parse status reporting."""

    def __init__(
        self,
        parent: tk.Widget,
        on_load_file: Callable[[], None],
        on_parse: Callable[[], None],
        on_clear: Callable[[], None],
        on_export_text: Callable[[], None],
    ) -> None:
        super().__init__(parent, padx=10, pady=10)
        self._on_load_file = on_load_file
        self._on_parse = on_parse
        self._on_clear = on_clear
        self._on_export_text = on_export_text

        self._build_widgets()

    def _build_widgets(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        header = tk.Label(
            self,
            text="Input Token Stream (tokenvalue, tokentype)",
            font=("Segoe UI", 10, "bold"),
        )
        header.grid(row=0, column=0, sticky="w", pady=(0, 6))

        toolbar = tk.Frame(self)
        toolbar.grid(row=1, column=0, sticky="ew", pady=(0, 8))
        for column in range(4):
            toolbar.grid_columnconfigure(column, weight=1)

        buttons = (
            ("Load File", self._on_load_file),
            ("Parse", self._on_parse),
            ("Clear", self._on_clear),
            ("Export Text", self._on_export_text),
        )
        for column, (label, command) in enumerate(buttons):
            tk.Button(toolbar, text=label, command=command).grid(
                row=0, column=column, sticky="ew", padx=(0 if column == 0 else 4, 0)
            )

        editor_frame = tk.Frame(self)
        editor_frame.grid(row=2, column=0, sticky="nsew")
        editor_frame.grid_rowconfigure(0, weight=1)
        editor_frame.grid_columnconfigure(0, weight=0)
        editor_frame.grid_columnconfigure(1, weight=1)
        editor_frame.grid_columnconfigure(2, weight=0)

        self.token_text = tk.Text(
            editor_frame,
            width=36,
            height=28,
            font=("Consolas", 10),
            wrap="none",
            undo=True,
        )
        self.line_numbers = tk.Text(
            editor_frame,
            width=5,
            height=28,
            font=("Consolas", 10),
            wrap="none",
            takefocus=0,
            cursor="arrow",
            state="disabled",
            bg="#f0f0f0",
            fg="#666666",
        )
        vertical_scrollbar = tk.Scrollbar(
            editor_frame, orient="vertical", command=self.token_text.yview
        )
        horizontal_scrollbar = tk.Scrollbar(
            editor_frame, orient="horizontal", command=self.token_text.xview
        )
        self.token_text.configure(
            yscrollcommand=lambda first, last: self._on_text_scroll(
                first, last, vertical_scrollbar
            ),
            xscrollcommand=horizontal_scrollbar.set,
        )
        self.token_text.grid(row=0, column=1, sticky="nsew")
        self.line_numbers.grid(row=0, column=0, sticky="ns")
        vertical_scrollbar.grid(row=0, column=2, sticky="ns")
        horizontal_scrollbar.grid(row=1, column=1, sticky="ew")

        self.token_text.bind("<<Modified>>", self._handle_editor_modified)
        self.token_text.bind("<Configure>", lambda _event: self._update_line_numbers())
        self.token_text.bind("<MouseWheel>", lambda _event: self._update_line_numbers())
        self.token_text.bind("<ButtonRelease-1>", lambda _event: self._update_line_numbers())
        self.token_text.bind("<KeyRelease>", lambda _event: self._update_line_numbers())
        self._update_line_numbers()

        self.status_label = tk.Label(
            self,
            text="READY",
            bg="#e0e0e0",
            fg="#222222",
            font=("Segoe UI", 10, "bold"),
            pady=8,
            wraplength=320,
            justify="left",
        )
        self.status_label.grid(row=3, column=0, sticky="ew", pady=(8, 0))

    def get_input_text(self) -> str:
        """Returns the full text inside the token editor."""
        return self.token_text.get("1.0", tk.END)

    def set_input_text(self, content: str) -> None:
        """Replaces the token editor contents with `content`."""
        self.token_text.delete("1.0", tk.END)
        self.token_text.insert("1.0", content)
        self.token_text.edit_modified(False)
        self._update_line_numbers()

    def _handle_editor_modified(self, _event: tk.Event) -> None:
        """Refreshes the line gutter after any edit."""
        self._update_line_numbers()

    def _on_text_scroll(
        self,
        first: str,
        last: str,
        scrollbar: tk.Scrollbar,
    ) -> None:
        """Keeps the vertical scrollbar and line-number gutter synchronized."""
        scrollbar.set(first, last)
        self.line_numbers.yview_moveto(float(first))

    def _update_line_numbers(self) -> None:
        """Rebuilds the read-only gutter from the editor's current line count."""
        if not hasattr(self, "line_numbers"):
            return

        last_line = int(self.token_text.index("end-1c").split(".", 1)[0])
        line_text = "\n".join(str(line) for line in range(1, last_line + 1))

        self.line_numbers.configure(state="normal")
        self.line_numbers.delete("1.0", tk.END)
        self.line_numbers.insert("1.0", line_text)
        self.line_numbers.configure(state="disabled")

    def set_status(self, accepted: bool, message: str) -> None:
        """Updates the status banner visually (green for ACCEPTED, red for REJECTED)."""
        if accepted:
            self.status_label.config(text=f"ACCEPTED: {message}", bg="#d4edda", fg="#155724")
        else:
            self.status_label.config(text=f"REJECTED: {message}", bg="#f8d7da", fg="#721c24")

    def reset_status(self) -> None:
        """Resets the status banner back to neutral READY state."""
        self.status_label.config(text="READY", bg="#e0e0e0", fg="#222222")