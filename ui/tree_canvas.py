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
        """
        TODO (Member 6):
            1. Create `self.canvas = tk.Canvas(self, bg="white")` with both horizontal
               and vertical `tk.Scrollbar` widgets properly linked via `xscrollcommand`
               and `yscrollcommand`.
            2. Bind click-and-drag panning (`<ButtonPress-1>`, `<B1-Motion>`) or mouse
               wheel scrolling so wide syntax trees are easy to inspect.
        """
        self.h_scroll = tk.Scrollbar(self, orient="horizontal")
        self.v_scroll = tk.Scrollbar(self, orient="vertical")
        self.canvas = tk.Canvas(
            self,
            bg="white",
            xscrollcommand=self.h_scroll.set,
            yscrollcommand=self.v_scroll.set,
        )
        self.h_scroll.config(command=self.canvas.xview)
        self.v_scroll.config(command=self.canvas.yview)

        self.v_scroll.pack(side="right", fill="y")
        self.h_scroll.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

    def render_layout(self, layout: TreeLayoutResult) -> None:
        """
        Clears the canvas and draws all edges and nodes from `layout`.

        TODO (Member 6):
            1. Call `self.clear()`.
            2. Set `self.canvas.config(scrollregion=(0, 0, layout.canvas_width, layout.canvas_height))`.
            3. Draw all `edge` items in `layout.edges` FIRST (so lines sit behind shapes):
               `self.canvas.create_line(edge.x1, edge.y1, edge.x2, edge.y2, width=1.5, fill="#333333")`
            4. Draw all `node` items in `layout.nodes`:
               - Compute bounding box:
                 `x1 = node.x - node.width / 2`, `y1 = node.y - node.height / 2`
                 `x2 = node.x + node.width / 2`, `y2 = node.y + node.height / 2`
               - If `node.node_kind == NodeKind.STATEMENT`:
                   `self.canvas.create_rectangle(x1, y1, x2, y2, fill="#eef6ff", outline="#1f4e79", width=1.8)`
               - Else (`NodeKind.EXPRESSION`):
                   `self.canvas.create_oval(x1, y1, x2, y2, fill="#fff8e7", outline="#8a5a00", width=1.8)`
               - Draw centered multi-line label:
                   `self.canvas.create_text(node.x, node.y, text=node.label, font=("Segoe UI", 9, "bold"), justify="center")`
        """
        raise NotImplementedError("TODO (Member 6): Implement TreeCanvas.render_layout")

    def clear(self) -> None:
        """Removes all drawn items from the canvas."""
        self.canvas.delete("all")