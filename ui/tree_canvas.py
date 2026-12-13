"""
File: ui/tree_canvas.py
Owner: Member 6 (Canvas Renderer, QA Test Suite & Release Packaging)

Purpose:
    Renders the visual TINY syntax tree onto a scrollable Tkinter Canvas using
    pre-computed coordinates from TreeLayoutEngine (Member 4):
      - NodeKind.STATEMENT  -> Rectangle (`canvas.create_rectangle`)
      - NodeKind.EXPRESSION -> Oval (`canvas.create_oval`)
      - Edges               -> Lines connecting parent-child and sibling nodes
"""

import tkinter as tk
from models.ast_node import NodeKind
from models.layout_node import TreeLayoutResult


class TreeCanvas(tk.Frame):
    """Scrollable drawing surface for the TINY syntax tree."""

    def __init__(self, parent: tk.Widget) -> None:
        super().__init__(parent)
        self._layout: TreeLayoutResult | None = None
        self._zoom = 1.0
        self._build_canvas()

    def _build_canvas(self) -> None:
        """Builds the scrollable canvas and click-and-drag pan controls."""
        toolbar = tk.Frame(self)
        toolbar.grid(row=0, column=0, sticky="ew")
        tk.Button(toolbar, text="Fit", command=self.fit_to_view).pack(side="left")
        tk.Button(toolbar, text="-", command=self.zoom_out, width=3).pack(side="left")
        tk.Button(toolbar, text="+", command=self.zoom_in, width=3).pack(side="left")

        self.h_scroll = tk.Scrollbar(self, orient="horizontal")
        self.v_scroll = tk.Scrollbar(self, orient="vertical")
        self.canvas = tk.Canvas(
            self,
            bg="white",
            xscrollcommand=self.h_scroll.set,
            yscrollcommand=self.v_scroll.set,
            highlightthickness=0,
        )
        self.h_scroll.config(command=self.canvas.xview)
        self.v_scroll.config(command=self.canvas.yview)

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.canvas.grid(row=1, column=0, sticky="nsew")
        self.v_scroll.grid(row=1, column=1, sticky="ns")
        self.h_scroll.grid(row=2, column=0, sticky="ew")

        self.canvas.bind("<ButtonPress-1>", self._start_pan)
        self.canvas.bind("<B1-Motion>", self._continue_pan)
        self.canvas.bind("<ButtonRelease-1>", self._end_pan)
        self.canvas.bind("<MouseWheel>", self._mouse_wheel)
        self._pan_start_x = 0
        self._pan_start_y = 0

    def _start_pan(self, event: tk.Event) -> None:
        self.canvas.scan_mark(event.x, event.y)
        self._pan_start_x = event.x
        self._pan_start_y = event.y

    def _continue_pan(self, event: tk.Event) -> None:
        self.canvas.scan_dragto(event.x, event.y, gain=1)

    def _end_pan(self, _event: tk.Event) -> None:
        self.canvas.scan_mark(0, 0)

    def _mouse_wheel(self, event: tk.Event) -> None:
        if event.delta:
            self.canvas.xview_scroll(-1 if event.delta > 0 else 1, "units")

    def render_layout(self, layout: TreeLayoutResult) -> None:
        """Clears the canvas and renders a layout produced by TreeLayoutEngine."""
        self._layout = layout
        self._zoom = 1.0
        self.after_idle(self.fit_to_view)

    def fit_to_view(self) -> None:
        """Scales the complete tree to fit the visible canvas area."""
        if self._layout is None or not self._layout.nodes:
            return

        available_width = max(self.canvas.winfo_width() - 20, 1)
        available_height = max(self.canvas.winfo_height() - 20, 1)
        self._zoom = min(
            available_width / self._layout.canvas_width,
            available_height / self._layout.canvas_height,
            1.0,
        )
        self._draw_layout()

    def zoom_in(self) -> None:
        """Enlarges the current tree view."""
        self._set_zoom(min(self._zoom * 1.25, 4.0))

    def zoom_out(self) -> None:
        """Reduces the current tree view."""
        self._set_zoom(max(self._zoom / 1.25, 0.05))

    def _set_zoom(self, zoom: float) -> None:
        if self._layout is None:
            return
        self._zoom = zoom
        self._draw_layout()

    def _draw_layout(self) -> None:
        layout = self._layout
        if layout is None:
            return

        self.canvas.delete("all")
        if not layout.nodes:
            width = max(layout.canvas_width, 400.0)
            height = max(layout.canvas_height, 300.0)
            self.canvas.config(scrollregion=(0, 0, width, height))
            return

        for edge in layout.edges:
            self.canvas.create_line(
                edge.x1 * self._zoom,
                edge.y1 * self._zoom,
                edge.x2 * self._zoom,
                edge.y2 * self._zoom,
                width=max(0.5, 1.5 * self._zoom),
                fill="#333333",
            )

        for node in layout.nodes:
            x1 = (node.x - node.width / 2.0) * self._zoom
            y1 = (node.y - node.height / 2.0) * self._zoom
            x2 = (node.x + node.width / 2.0) * self._zoom
            y2 = (node.y + node.height / 2.0) * self._zoom

            if node.node_kind == NodeKind.STATEMENT:
                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill="#eef6ff",
                    outline="#1f4e79",
                    width=max(0.5, 1.8 * self._zoom),
                )
            elif node.node_kind == NodeKind.EXPRESSION:
                self.canvas.create_oval(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill="#fff8e7",
                    outline="#8a5a00",
                    width=max(0.5, 1.8 * self._zoom),
                )

            self.canvas.create_text(
                node.x * self._zoom,
                node.y * self._zoom,
                text=node.label,
                font=("Segoe UI", max(1, round(9 * self._zoom)), "bold"),
                justify="center",
                fill="#222222",
            )

        scroll_width = layout.canvas_width * self._zoom
        scroll_height = layout.canvas_height * self._zoom
        self.canvas.config(scrollregion=(0, 0, scroll_width, scroll_height))

    def clear(self) -> None:
        """Removes all drawn items from the canvas."""
        self._layout = None
        self._zoom = 1.0
        self.canvas.delete("all")
        self.canvas.config(scrollregion=(0, 0, 0, 0))
        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)