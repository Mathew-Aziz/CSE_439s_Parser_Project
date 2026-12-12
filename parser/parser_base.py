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
        Raises TinySyntaxError (with line number, expected and found token)
        otherwise, e.g.:
            "Syntax Error at line 6: Expected 'THEN', found 'fact' (IDENTIFIER)."
        """
        token = self.current_token()
        if token.type == expected_type:
            self.advance()
            return token
        raise TinySyntaxError(self.error_message(expected_type.value, token))

    @staticmethod
    def error_message(expected: str, token: Token) -> str:
        """Builds the uniform syntax-error message used by all parsers."""
        return (
            f"Syntax Error at line {token.line_number}: "
            f"Expected '{expected}', found '{token.value}' ({token.type.value})."
        )
