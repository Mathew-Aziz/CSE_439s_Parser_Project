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

    # TODO (Member 6):
    #   Add a test verifying that every node center + half-width/height stays
    #   within [0, layout.canvas_width] and [0, layout.canvas_height].


if __name__ == "__main__":
    unittest.main()