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

    # ------------------------------------------------------------------
    # Public entry point
    # ------------------------------------------------------------------
    @classmethod
    def compute(cls, root: Optional[SyntaxTreeNode]) -> TreeLayoutResult:
        """
        Entry point called by MainWindow (Member 5) after a successful parse.
        Returns positioned nodes, edges and the padded canvas size.
        """
        if root is None:
            return TreeLayoutResult([], [], 400.0, 300.0)

        nodes: list[LayoutNode] = []
        edges: list[EdgeCoord] = []

        start_x = cls.PADDING
        center_y = cls.PADDING + cls.NODE_HEIGHT / 2.0
        cls._place_chain(root, start_x, center_y, nodes, edges)

        max_x = max(n.x + n.width / 2.0 for n in nodes)
        max_y = max(n.y + n.height / 2.0 for n in nodes)
        canvas_width = max_x + cls.PADDING
        canvas_height = max_y + cls.PADDING
        return TreeLayoutResult(nodes, edges, canvas_width, canvas_height)

    # ------------------------------------------------------------------
    # Pass 1 - measuring
    # ------------------------------------------------------------------
    @classmethod
    def _self_span(cls, node: SyntaxTreeNode) -> float:
        """Width reserved by ONE node: max(its own box, the block of its children)."""
        children = [c for c in (node.children or []) if c is not None]
        if not children:
            return cls.NODE_WIDTH
        children_width = sum(cls._measure_chain_width(c) for c in children)
        children_width += cls.H_GAP * (len(children) - 1)
        return max(cls.NODE_WIDTH, children_width)

    @classmethod
    def _measure_chain_width(cls, node: Optional[SyntaxTreeNode]) -> float:
        """
        Total width of `node` plus its whole .sibling chain:
            self_span + H_GAP + chain_width(node.sibling) + ...
        Written as a loop so very long statement sequences cannot hit
        Python's recursion limit.
        """
        if node is None:
            return 0.0
        total = 0.0
        first = True
        while node is not None:
            if not first:
                total += cls.H_GAP
            total += cls._self_span(node)
            first = False
            node = node.sibling
        return total

    # ------------------------------------------------------------------
    # Pass 2 - placing
    # ------------------------------------------------------------------
    @classmethod
    def _place_chain(
        cls,
        node: Optional[SyntaxTreeNode],
        start_x: float,
        center_y: float,
        nodes: list[LayoutNode],
        edges: list[EdgeCoord],
    ) -> None:
        """
        Place `node`, all of its descendants, and its .sibling chain.
        Siblings sit on the SAME row, to the right of the previous node's
        full reserved span.
        """
        prev_x: Optional[float] = None
        cursor = start_x

        while node is not None:
            span = cls._self_span(node)
            node_x = cursor + span / 2.0   # centered above its children block

            nodes.append(
                LayoutNode(
                    x=node_x,
                    y=center_y,
                    width=cls.NODE_WIDTH,
                    height=cls.NODE_HEIGHT,
                    label=node.label,
                    node_kind=node.node_kind,
                )
            )

            # Horizontal link from the previous sibling
            if prev_x is not None:
                edges.append(EdgeCoord(prev_x, center_y, node_x, center_y, is_sibling=True))

            # Children block, centered under this node
            children = [c for c in (node.children or []) if c is not None]
            if children:
                children_width = sum(cls._measure_chain_width(c) for c in children)
                children_width += cls.H_GAP * (len(children) - 1)
                child_cursor = cursor + (span - children_width) / 2.0
                child_y = center_y + cls.V_GAP
                for child in children:
                    child_x = child_cursor + cls._self_span(child) / 2.0
                    edges.append(EdgeCoord(node_x, center_y, child_x, child_y, is_sibling=False))
                    cls._place_chain(child, child_cursor, child_y, nodes, edges)
                    child_cursor += cls._measure_chain_width(child) + cls.H_GAP

            prev_x = node_x
            cursor += span + cls.H_GAP
            node = node.sibling
