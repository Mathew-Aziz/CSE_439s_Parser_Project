"""
File: models/ast_node.py
Owners:
    - Member 1 (Statement Parser): Uses `NodeKind.STATEMENT` and `.sibling` chaining.
    - Member 2 (Expression Parser): Uses `NodeKind.EXPRESSION` and builds leaf/op nodes.

Purpose:
    Shared Abstract Syntax Tree (AST) node contract. Follows Kenneth Louden's
    TINY syntax tree convention (Figure 3.9 in the specification):
      - Statements -> Drawn as RECTANGLES (if, repeat, assign, read, write)
      - Expressions -> Drawn as OVALS (op, const, id)
      - `children` -> Structural downward branches (conditions, bodies, operands)
      - `sibling`  -> Horizontal right-hand link to the next statement in a block
"""

from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class NodeKind(str, Enum):
    STATEMENT = "STATEMENT"    # Rendered as a rectangle on the GUI canvas
    EXPRESSION = "EXPRESSION"  # Rendered as an oval on the GUI canvas


@dataclass
class SyntaxTreeNode:
    node_kind: NodeKind
    label: str  # Multi-line display text inside shape, e.g. "assign\n(fact)" or "op\n(<)"
    children: list[SyntaxTreeNode] = field(default_factory=list)
    sibling: Optional[SyntaxTreeNode] = None

    # TODO (Member 1 & Member 2):
    #   1. Keep `label` formatting consistent with Figure 3.9:
    #        - Statements: "read\n(x)", "if", "assign\n(fact)", "repeat", "write"
    #        - Expressions: "op\n(<)", "const\n(0)", "id\n(x)"
    #   2. Member 1: Attach sequential statements in `stmt_sequence` via `.sibling`.
    #   3. Member 2: Attach left/right operands of binary operators to `.children`.
    def add_child(self, child: Optional[SyntaxTreeNode]) -> None:
        if child is not None:
            self.children.append(child)