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
        if raw_text is None or not raw_text.strip():
            raise TokenValidationError("Input token list is empty.")

        tokens: list[Token] = []
        for line_number, line in enumerate(raw_text.splitlines(), start=1):
            if line.strip():
                tokens.append(cls._parse_line(line, line_number))

        last_line_number = tokens[-1].line_number
        tokens.append(Token(value="EOF", type=TokenType.EOF, line_number=last_line_number + 1))
        return tokens

    @classmethod
    def _parse_line(cls, line: str, line_number: int) -> Token:
        if "," not in line:
            raise TokenValidationError(
                f"Line {line_number}: Expected 'tokenvalue, tokentype'."
            )

        raw_value, raw_type = line.rsplit(",", 1)
        value, type_name = raw_value.strip(), raw_type.strip()

        if not value:
            raise TokenValidationError(f"Line {line_number}: Missing token value.")

        token_type = cls._ALLOWED_TYPES.get(type_name)
        if token_type is None:
            raise TokenValidationError(
                f"Line {line_number}: Unknown token type '{type_name}'."
            )

        return Token(value=value, type=token_type, line_number=line_number)