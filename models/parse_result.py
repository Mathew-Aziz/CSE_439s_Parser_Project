"""
File: models/parse_result.py
Owner: Member 1 (EBNF Architect & Statement Parser)

Purpose:
    Standardized return contract passed from the Parser Engine to MainWindow.
    Guarantees the GUI receives either a valid AST root or a descriptive error.
"""

from dataclasses import dataclass
from typing import Optional
from models.ast_node import SyntaxTreeNode


@dataclass
class ParseResult:
    is_accepted: bool
    root: Optional[SyntaxTreeNode] = None
    error_message: Optional[str] = None
    text_tree: str = ""  # Indented text representation (Output Requirement #3)

    # TODO (Member 1):
    #   Use `ParseResult.success(root, text_tree)` when parsing reaches EOF cleanly,
    #   and `ParseResult.failure(error_message)` on any syntax or trailing-token error.
    @classmethod
    def success(cls, root: SyntaxTreeNode, text_tree: str = "") -> "ParseResult":
        return cls(is_accepted=True, root=root, error_message=None, text_tree=text_tree)

    @classmethod
    def failure(cls, error_message: str) -> "ParseResult":
        return cls(is_accepted=False, root=None, error_message=error_message, text_tree="")