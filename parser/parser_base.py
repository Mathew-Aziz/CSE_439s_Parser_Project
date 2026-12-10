"""
File: parser/parser_base.py
Owner: Member 1 (EBNF Architect & Statement Parser)

Purpose:
    Base parser state machine managing the token index cursor, lookahead,
    token consumption (`match`), and uniform syntax error reporting.
    Inherited by ExpressionParser (Member 2) and StatementParser (Member 1).
"""

from models.token import Token, TokenType


class TinySyntaxError(Exception):
    """Raised when the token stream violates TINY EBNF grammar rules."""


class ParserBase:
    """Provides cursor navigation and token-matching primitives."""

    def __init__(self, tokens: list[Token]) -> None:
        if not tokens:
            raise ValueError("ParserBase requires a non-empty token list ending with EOF.")
        self.tokens: list[Token] = tokens
        self.pos: int = 0

    def current_token(self) -> Token:
        """Returns the current lookahead Token without advancing."""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]  # Always returns trailing EOF token

    def advance(self) -> Token:
        """Consumes and returns the current token, moving the cursor forward."""
        token = self.current_token()
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
        return token

    def match(self, expected_type: TokenType) -> Token:
        """
        Verifies that the current token matches `expected_type` and consumes it.

        TODO (Member 1):
            1. Inspect `token = self.current_token()`.
            2. If `token.type == expected_type`, call `self.advance()` and return `token`.
            3. Otherwise, raise `TinySyntaxError` with a descriptive message containing
               `token.line_number`, `expected_type.value`, and `token.value`/`token.type.value`
               (e.g., "Syntax Error at line 6: Expected 'THEN', found 'fact' (IDENTIFIER).").
        """
        raise NotImplementedError("TODO (Member 1): Implement ParserBase.match")