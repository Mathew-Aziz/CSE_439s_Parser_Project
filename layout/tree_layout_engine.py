"""
File: layout/tree_layout_engine.py
Owner: Member 4 (Syntax Tree Layout Engine)

Purpose:
    Transforms a SyntaxTreeNode LCRS tree into positioned LayoutNode boxes/ovals
    and EdgeCoord lines without node overlaps. Decouples geometry math from
    Tkinter rendering (Member 6).
"""

from typing import Optional
from models.ast_node import SyntaxTreeNode
from models.layout_node import EdgeCoord, LayoutNode, TreeLayoutResult


class TreeLayoutEngine:
    """Computes 2D bounding boxes and coordinates for LCRS syntax trees."""

    # Default node dimensions and spacing constants (in pixels)
    NODE_WIDTH: float = 92.0
    NODE_HEIGHT: float = 48.0
    H_GAP: float = 36.0       # Minimum horizontal gap between adjacent subtrees/siblings
    V_GAP: float = 80.0       # Vertical distance between parent center and child center
    PADDING: float = 50.0     # Outer canvas margin

    @classmethod
    def compute(cls, root: Optional[SyntaxTreeNode]) -> TreeLayoutResult:
        """
        Entry point called by MainWindow (Member 5) after a successful parse.

        TODO (Member 4):
            1. If `root is None`, return `TreeLayoutResult([], [], 400.0, 300.0)`.
            2. Pass 1 — Measure Subtree Widths (`_measure_chain_width(node)`):
               - For a single node:
                   `children_width` = sum of `_measure_chain_width(c)` for `c` in `node.children`
                   plus `H_GAP * (len(node.children) - 1)`.
                   `self_span` = `max(cls.NODE_WIDTH, children_width)`.
               - For a sibling chain (`node` -> `node.sibling` -> ...):
                   Total horizontal span is `self_span + H_GAP + _measure_chain_width(node.sibling)`.
                   (This guarantees a wide `if` or `repeat` body pushes its right-hand
                   `.sibling` statement far enough right to prevent overlaps.)
            3. Pass 2 — Assign Coordinates (`_place_chain(node, start_x, center_y, nodes, edges)`):
               - Center `node` above its own children block (`node_x`), and record a
                 `LayoutNode(x=node_x, y=center_y, width=NODE_WIDTH, height=NODE_HEIGHT, ...)`.
               - Recursively place each child chain at `center_y + V_GAP` and append
                 downward `EdgeCoord(..., is_sibling=False)` from `(node_x, center_y)`
                 to `(child_x, child_y)`.
               - If `node.sibling` exists, place it at `start_x + self_span + H_GAP` on
                 the SAME `center_y` row, and append horizontal `EdgeCoord(..., is_sibling=True)`
                 from `(node_x, center_y)` to `(sibling_x, center_y)`.
            4. Compute total `canvas_width` and `canvas_height` (max X/Y + `PADDING`)
               and return `TreeLayoutResult(nodes, edges, canvas_width, canvas_height)`.
        """
        raise NotImplementedError("TODO (Member 4): Implement TreeLayoutEngine.compute")