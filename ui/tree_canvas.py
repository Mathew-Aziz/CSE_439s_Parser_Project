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
        self._build_canvas()

    def _build_canvas(self) -> None:
        """Builds the scrollable canvas and click-and-drag pan controls."""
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

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scroll.grid(row=0, column=1, sticky="ns")
        self.h_scroll.grid(row=1, column=0, sticky="ew")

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
        self.clear()

        if not layout.nodes:
            width = max(layout.canvas_width, 400.0)
            height = max(layout.canvas_height, 300.0)
            self.canvas.config(scrollregion=(0, 0, width, height))
            return

        for edge in layout.edges:
            self.canvas.create_line(
                edge.x1,
                edge.y1,
                edge.x2,
                edge.y2,
                width=1.5,
                fill="#333333",
            )

        for node in layout.nodes:
            x1 = node.x - node.width / 2.0
            y1 = node.y - node.height / 2.0
            x2 = node.x + node.width / 2.0
            y2 = node.y + node.height / 2.0

            if node.node_kind == NodeKind.STATEMENT:
                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill="#eef6ff",
                    outline="#1f4e79",
                    width=1.8,
                )
            elif node.node_kind == NodeKind.EXPRESSION:
                self.canvas.create_oval(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill="#fff8e7",
                    outline="#8a5a00",
                    width=1.8,
                )

            self.canvas.create_text(
                node.x,
                node.y,
                text=node.label,
                font=("Segoe UI", 9, "bold"),
                justify="center",
                fill="#222222",
            )

        bounds_x = max(node.x + node.width / 2.0 for node in layout.nodes)
        bounds_y = max(node.y + node.height / 2.0 for node in layout.nodes)
        scroll_width = max(layout.canvas_width, bounds_x)
        scroll_height = max(layout.canvas_height, bounds_y)
        self.canvas.config(scrollregion=(0, 0, scroll_width, scroll_height))

    def clear(self) -> None:
        """Removes all drawn items from the canvas."""
        self.canvas.delete("all")
        self.canvas.config(scrollregion=(0, 0, 0, 0))
        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)