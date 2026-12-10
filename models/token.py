"""
File: models/token.py
Owner: Member 3 (Token Ingestion, File I/O & Input Validation)

Purpose:
    Defines the TokenType enumeration (matching the exact spelling and casing
    from the project specification) and the Token dataclass.
"""

from dataclasses import dataclass
from enum import Enum


class TokenType(str, Enum):
    """
    Exact 19 token types defined in Section II of the project specification.
    NOTE: `ELSE` is intentionally omitted because it is not listed in the
    specification's token table. Do not alter spelling or capitalization.
    """
    SEMICOLON = "SEMICOLON"
    IF = "IF"
    THEN = "THEN"
    END = "END"
    REPEAT = "REPEAT"
    UNTIL = "UNTIL"
    IDENTIFIER = "IDENTIFIER"
    ASSIGN = "ASSIGN"
    READ = "READ"
    WRITE = "WRITE"
    LESSTHAN = "LESSTHAN"
    EQUAL = "EQUAL"
    PLUS = "PLUS"
    MINUS = "MINUS"
    MULT = "MULT"
    DIV = "DIV"
    OPENBRACKET = "OPENBRACKET"
    CLOSEDBRACKET = "CLOSEDBRACKET"
    NUMBER = "NUMBER"
    EOF = "EOF"  # Internal sentinel appended by TokenStreamLoader after last token


@dataclass(frozen=True)
class Token:
    """Represents a single lexical token read from the input stream."""
    value: str
    type: TokenType
    line_number: int  # 1-based line number in input text/file for error reporting

    # TODO (Member 3):
    #   Add a helper method `__str__` or `format_display()` if needed for clean
    #   syntax error messages (e.g., `f"'{self.value}' ({self.type.value})"`).