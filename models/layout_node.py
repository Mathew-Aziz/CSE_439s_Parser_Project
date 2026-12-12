"""
File: models/layout_node.py
Owner: Member 4 (Syntax Tree Layout Engine)

Purpose:
    Data contracts passed from TreeLayoutEngine (Member 4) to TreeCanvas (Member 6).
    Decouples tree coordinate geometry from Tkinter drawing calls.
"""

from dataclasses import dataclass
from models.ast_node import NodeKind


@dataclass(frozen=True)
class LayoutNode:
    """Represents a positioned node box/oval on the 2D canvas."""
    x: float             # Center X coordinate in canvas pixels
    y: float             # Center Y coordinate in canvas pixels
    width: float         # Node bounding width
    height: float        # Node bounding height
    label: str           # Text to render centered inside the shape
    node_kind: NodeKind  # STATEMENT (rectangle) vs EXPRESSION (oval)


@dataclass(frozen=True)
class EdgeCoord:
    """Represents a connecting line between a parent-child or sibling pair."""
    x1: float
    y1: float
    x2: float
    y2: float
    is_sibling: bool = False  # True for horizontal sibling links, False for downward child links


@dataclass
class TreeLayoutResult:
    """Complete geometric layout ready for canvas rendering."""
    nodes: list[LayoutNode]
    edges: list[EdgeCoord]
    canvas_width: float   # max right edge of any node + TreeLayoutEngine.PADDING
    canvas_height: float  # max bottom edge of any node + TreeLayoutEngine.PADDING
    # Member 6 uses these for the Tkinter scrollregion: (0, 0, canvas_width, canvas_height)
