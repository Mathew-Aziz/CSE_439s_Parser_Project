"""
File: io_handler/token_loader.py
Owner: Member 3 (Token Ingestion, File I/O & Input Validation)

Purpose:
    Parses raw lines formatted as `tokenvalue, tokentype` (from either the GUI
    textbox or FileHandler) into a validated list of Token objects.
"""

from models.token import Token, TokenType


class TokenValidationError(Exception):
    """Raised when input text is empty or contains malformed/unknown tokens."""


class TokenStreamLoader:
    """Validates and converts `tokenvalue, tokentype` text into Token objects."""

    # Allowed public token types (excludes internal EOF sentinel)
    _ALLOWED_TYPES: dict[str, TokenType] = {
        t.value: t for t in TokenType if t is not TokenType.EOF
    }

    @classmethod
    def load_from_text(cls, raw_text: str) -> list[Token]:
        """
        Parses multi-line `tokenvalue, tokentype` input into a list of Tokens.

        TODO (Member 3):
            1. Check if `raw_text` is None or blank -> raise TokenValidationError
               ("Input token list is empty.").
            2. Iterate over `raw_text.splitlines()` with `enumerate(..., start=1)` so
               `line_number` always matches the user's visible line number.
            3. Skip completely blank/whitespace-only lines.
            4. Verify `","` exists in the line; otherwise raise TokenValidationError
               with the exact line number (e.g., "Line 4: Expected 'tokenvalue, tokentype'").
            5. Split from the right using `line.rsplit(",", 1)` and `.strip()` both
               `raw_value` and `raw_type`.
            6. Validate `raw_value != ""` (missing token value) and verify `raw_type`
               is in `cls._ALLOWED_TYPES` (case-sensitive check per Section VIII Note 1).
            7. Ensure at least one real token was parsed, then append a final
               `Token(value="EOF", type=TokenType.EOF, line_number=last_line + 1)`.
        """
        raise NotImplementedError("TODO (Member 3): Implement TokenStreamLoader.load_from_text")