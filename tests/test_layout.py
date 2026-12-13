"""
File: tests/test_layout.py
Owners:
    - Member 6 (QA Lead): Implements geometric overlap assertions.
    - Member 4 (Syntax Tree Layout Engine): Verifies layout output passes all checks.

Purpose:
    Validates that TreeLayoutEngine computes non-overlapping node coordinates
    and positive canvas bounds for Left-Child, Right-Sibling syntax trees.
    Run from repo root with: `python -m unittest discover -s tests`
"""

import unittest
from layout.tree_layout_engine import TreeLayoutEngine
from models.ast_node import NodeKind, SyntaxTreeNode
from tests.mock_ast import build_factorial_mock_ast


class TestTreeLayout(unittest.TestCase):
    """Geometry and overlap tests for TreeLayoutEngine."""

    def test_factorial_tree_has_no_overlapping_nodes(self) -> None:
        """Every pair of positioned LayoutNodes must have disjoint bounding rectangles."""
        root = build_factorial_mock_ast()
        layout = TreeLayoutEngine.compute(root)

        self.assertGreater(len(layout.nodes), 0)
        self.assertGreater(layout.canvas_width, 0)
        self.assertGreater(layout.canvas_height, 0)

        for i, a in enumerate(layout.nodes):
            a_left, a_right = a.x - a.width / 2, a.x + a.width / 2
            a_top, a_bottom = a.y - a.height / 2, a.y + a.height / 2

            for j in range(i + 1, len(layout.nodes)):
                b = layout.nodes[j]
                b_left, b_right = b.x - b.width / 2, b.x + b.width / 2
                b_top, b_bottom = b.y - b.height / 2, b.y + b.height / 2

                overlaps_x = a_left < b_right and a_right > b_left
                overlaps_y = a_top < b_bottom and a_bottom > b_top
                self.assertFalse(
                    overlaps_x and overlaps_y,
                    f"Node '{a.label}' overlaps with '{b.label}'",
                )

    def test_nested_layout_bounds_and_edges(self) -> None:
        """Nested trees remain inside the canvas and all edges reference real coordinates."""
        root = SyntaxTreeNode(NodeKind.STATEMENT, "if")
        condition = SyntaxTreeNode(NodeKind.EXPRESSION, "op\n(<)")
        condition.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(a)"))
        condition.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "const\n(10)"))
        body = SyntaxTreeNode(NodeKind.STATEMENT, "repeat")
        body.add_child(SyntaxTreeNode(NodeKind.STATEMENT, "assign\n(b)"))
        body.children[0].add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(b)"))
        body.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(b)"))
        root.children.extend([condition, body])

        layout = TreeLayoutEngine.compute(root)

        self.assertEqual(len(layout.nodes), 8)
        self.assertGreater(len(layout.edges), 0)
        for node in layout.nodes:
            self.assertGreater(node.width, 0)
            self.assertGreater(node.height, 0)
            self.assertGreaterEqual(node.x - node.width / 2, 0)
            self.assertGreaterEqual(node.y - node.height / 2, 0)
            self.assertLessEqual(node.x + node.width / 2, layout.canvas_width)
            self.assertLessEqual(node.y + node.height / 2, layout.canvas_height)

    def test_empty_layout_is_safe(self) -> None:
        layout = TreeLayoutEngine.compute(None)
        self.assertEqual(layout.nodes, [])
        self.assertEqual(layout.edges, [])
        self.assertGreater(layout.canvas_width, 0)
        self.assertGreater(layout.canvas_height, 0)

    def test_single_node_layout(self) -> None:
        root = SyntaxTreeNode(NodeKind.STATEMENT, "read\n(x)")
        layout = TreeLayoutEngine.compute(root)
        self.assertEqual(len(layout.nodes), 1)
        self.assertEqual(layout.edges, [])
        node = layout.nodes[0]
        self.assertEqual(node.label, "read\n(x)")
        self.assertGreaterEqual(node.x - node.width / 2, 0)


if __name__ == "__main__":
    unittest.main()