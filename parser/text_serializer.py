"""
File: parser/text_serializer.py
Owner: Member 2 (Expression Parser & AST Construction)

Purpose:
    Serializes a SyntaxTreeNode LCRS tree into a readable, indented text tree
    for file export or console output (Project Specification Section III, Item 3).
"""

from typing import Optional
from models.ast_node import SyntaxTreeNode


class TextTreeSerializer:
    """Walks children and horizontal siblings to render an indented text tree."""

    @classmethod
    def serialize(cls, root: Optional[SyntaxTreeNode]) -> str:
        """
        Converts an AST rooted at `root` into a formatted multi-line string.

        TODO (Member 2):
            1. If `root is None`, return "".
            2. Walk the sibling chain (`node = root; while node is not None: ...`):
               - Format `clean_label = node.label.replace("\\n", " ")`
                 (e.g., "assign (fact)", "op (<)", "const (0)").
               - Append indented line `"  " * indent + clean_label`.
               - Recursively serialize each `child` in `node.children` at `indent + 1`.
               - Advance `node = node.sibling` at the SAME `indent` level (because
                 siblings belong to the same statement sequence block).
            3. Join lines with `"\\n"` and return the string.
        """
        lines: list[str] = []
        cls._walk(root, 0, lines)
        return "\n".join(lines)

    @classmethod
    def _walk(cls, node: Optional[SyntaxTreeNode], indent: int, lines: list[str]) -> None:
        """Appends `node` and its sibling chain at `indent`; children go one level deeper."""
        while node is not None:
            lines.append("  " * indent + node.label.replace("\n", " "))
            for child in node.children:
                cls._walk(child, indent + 1, lines)
            node = node.sibling