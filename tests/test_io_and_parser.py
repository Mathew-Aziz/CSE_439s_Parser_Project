"""
File: tests/test_io_and_parser.py
Owners:
    - Member 6 (QA Lead): Writes and runs the automated test suite.
    - Members 1, 2, 3: Verify their modules pass every test case before merging.

Purpose:
    Automated unit tests covering TokenStreamLoader, ExpressionParser,
    StatementParser, and error-handling edge cases.
    Run from repo root with: `python -m unittest discover -s tests`
"""

import unittest
from pathlib import Path
from io_handler.token_loader import TokenStreamLoader, TokenValidationError
from parser.statement_parser import StatementParser


class TestIoAndParser(unittest.TestCase):
    """End-to-end backend tests for token ingestion and recursive-descent parsing."""

    def test_valid_factorial_sample(self) -> None:
        """Section IV factorial token stream must be ACCEPTED and produce root `read\n(x)`."""
        sample_path = Path("samples/factorial_tokens.txt")
        raw_text = sample_path.read_text(encoding="utf-8")
        tokens = TokenStreamLoader.load_from_text(raw_text)
        result = StatementParser(tokens).parse()

        self.assertTrue(result.is_accepted, f"Expected ACCEPTED, got error: {result.error_message}")
        self.assertIsNotNone(result.root)
        self.assertEqual(result.root.label, "read\n(x)")
        self.assertIsNotNone(result.root.sibling)
        self.assertEqual(result.root.sibling.label, "if")

    def test_rejects_lowercase_token_type(self) -> None:
        """Section VIII Note 1: Token types are case-sensitive (`read` != `READ`)."""
        with self.assertRaises(TokenValidationError):
            TokenStreamLoader.load_from_text("x, identifier")

    def test_rejects_trailing_tokens_after_program(self) -> None:
        """Trailing tokens after a complete program must trigger a syntax rejection."""
        raw = "read, READ\nx, IDENTIFIER\nread, READ\ny, IDENTIFIER"
        tokens = TokenStreamLoader.load_from_text(raw)
        result = StatementParser(tokens).parse()
        self.assertFalse(result.is_accepted)

    # TODO (Member 6):
    #   Add additional unit tests for:
    #     1. Left-associative subtraction (`a - b - c` -> outer `op (-)` has right child `id (c)`).
    #     2. Operator precedence (`a + b * c` -> root `op (+)` has right child `op (*)`).
    #     3. Missing `END` in `if` and missing `UNTIL` in `repeat`.
    #     4. Empty input string and missing comma in token lines.


if __name__ == "__main__":
    unittest.main()