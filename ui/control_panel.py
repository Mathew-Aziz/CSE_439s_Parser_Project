"""
File: ui/control_panel.py
Owner: Member 5 (Desktop GUI Shell & User Interaction)

Purpose:
    Left-hand GUI panel containing:
      1. Action buttons: "Load File", "Parse", "Clear", "Export Text Tree"
      2. Scrollable multiline Text widget for entering `tokenvalue, tokentype` pairs
      3. Clear ACCEPTED (green) / REJECTED (red) status banner + error details
"""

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
        """
        TODO (Member 5):
            1. Add a header label ("Input Token Stream (tokenvalue, tokentype)").
            2. Create a button toolbar with:
               - "Load File"        -> command=self._on_load_file
               - "Parse"            -> command=self._on_parse
               - "Clear"            -> command=self._on_clear
               - "Export Text Tree" -> command=self._on_export_text
            3. Create a scrollable `tk.Text` editor (`self.token_text`) with a vertical
               `tk.Scrollbar` so users can paste or edit token lists directly.
            4. Create a prominent status banner (`self.status_label`) at the bottom
               that displays "READY", "ACCEPTED", or "REJECTED: <reason>".
        """
        # Minimal functional placeholder so the app launches on Day 1:
        header = tk.Label(self, text="Input Tokens (tokenvalue, tokentype):", font=("Segoe UI", 10, "bold"))
        header.pack(anchor="w", pady=(0, 6))

        btn_frame = tk.Frame(self)
        btn_frame.pack(fill="x", pady=(0, 8))
        tk.Button(btn_frame, text="Load File", command=self._on_load_file).pack(side="left", padx=(0, 4))
        tk.Button(btn_frame, text="Parse", command=self._on_parse).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Clear", command=self._on_clear).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Export Text", command=self._on_export_text).pack(side="left", padx=4)

        self.token_text = tk.Text(self, width=36, height=28, font=("Consolas", 10))
        self.token_text.pack(fill="both", expand=True)

        self.status_label = tk.Label(
            self,
            text="Status: READY",
            bg="#e0e0e0",
            fg="#222222",
            font=("Segoe UI", 10, "bold"),
            pady=8,
            wraplength=280,
            justify="left",
        )
        self.status_label.pack(fill="x", pady=(8, 0))

    def get_input_text(self) -> str:
        """Returns the full text inside the token editor."""
        return self.token_text.get("1.0", tk.END)

    def set_input_text(self, content: str) -> None:
        """Replaces the token editor contents with `content`."""
        self.token_text.delete("1.0", tk.END)
        self.token_text.insert("1.0", content)

    def set_status(self, accepted: bool, message: str) -> None:
        """Updates the status banner visually (green for ACCEPTED, red for REJECTED)."""
        if accepted:
            self.status_label.config(text=f"ACCEPTED: {message}", bg="#d4edda", fg="#155724")
        else:
            self.status_label.config(text=f"REJECTED: {message}", bg="#f8d7da", fg="#721c24")

    def reset_status(self) -> None:
        """Resets the status banner back to neutral READY state."""
        self.status_label.config(text="Status: READY", bg="#e0e0e0", fg="#222222")