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

    def test_operator_precedence(self) -> None:
        """Multiplication binds more tightly than addition."""
        raw = "a, IDENTIFIER\n:=, ASSIGN\nb, IDENTIFIER\n+, PLUS\nc, IDENTIFIER\n*, MULT\nd, IDENTIFIER"
        result = StatementParser(TokenStreamLoader.load_from_text(raw)).parse()

        self.assertTrue(result.is_accepted)
        expression = result.root.children[0]
        self.assertEqual(expression.label, "op\n(+)")
        self.assertEqual(expression.children[0].label, "id\n(b)")
        self.assertEqual(expression.children[1].label, "op\n(*)")
        self.assertEqual(expression.children[1].children[0].label, "id\n(c)")
        self.assertEqual(expression.children[1].children[1].label, "id\n(d)")

    def test_left_associative_subtraction(self) -> None:
        """Repeated subtraction is grouped from the left."""
        raw = "a, IDENTIFIER\n:=, ASSIGN\nb, IDENTIFIER\n-, MINUS\nc, IDENTIFIER\n-, MINUS\nd, IDENTIFIER"
        result = StatementParser(TokenStreamLoader.load_from_text(raw)).parse()

        self.assertTrue(result.is_accepted)
        expression = result.root.children[0]
        self.assertEqual(expression.label, "op\n(-)")
        self.assertEqual(expression.children[0].label, "op\n(-)")
        self.assertEqual(expression.children[0].children[0].label, "id\n(b)")
        self.assertEqual(expression.children[0].children[1].label, "id\n(c)")
        self.assertEqual(expression.children[1].label, "id\n(d)")

    def test_missing_if_end_is_rejected(self) -> None:
        raw = "if, IF\n1, NUMBER\n<, LESSTHAN\n2, NUMBER\nthen, THEN\nwrite, WRITE\n1, NUMBER"
        result = StatementParser(TokenStreamLoader.load_from_text(raw)).parse()
        self.assertFalse(result.is_accepted)
        self.assertIn("END", result.error_message)

    def test_missing_repeat_until_is_rejected(self) -> None:
        raw = "repeat, REPEAT\nwrite, WRITE\n1, NUMBER"
        result = StatementParser(TokenStreamLoader.load_from_text(raw)).parse()
        self.assertFalse(result.is_accepted)
        self.assertIn("UNTIL", result.error_message)

    def test_empty_input_is_rejected(self) -> None:
        with self.assertRaises(TokenValidationError):
            TokenStreamLoader.load_from_text("   ")

    def test_missing_comma_is_rejected(self) -> None:
        with self.assertRaisesRegex(TokenValidationError, "Expected 'tokenvalue, tokentype'"):
            TokenStreamLoader.load_from_text("read READ")

    def test_nested_if_repeat_sample_is_accepted(self) -> None:
        raw_text = Path("samples/nested_if_repeat.txt").read_text(encoding="utf-8")
        result = StatementParser(TokenStreamLoader.load_from_text(raw_text)).parse()
        self.assertTrue(result.is_accepted, f"Expected ACCEPTED, got error: {result.error_message}")
        self.assertIsNotNone(result.root)

    def test_invalid_syntax_sample_is_rejected(self) -> None:
        raw_text = Path("samples/invalid_syntax.txt").read_text(encoding="utf-8")
        result = StatementParser(TokenStreamLoader.load_from_text(raw_text)).parse()
        self.assertFalse(result.is_accepted)
        self.assertIn("THEN", result.error_message)


if __name__ == "__main__":
    unittest.main()