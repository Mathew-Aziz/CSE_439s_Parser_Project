"""
File: parser/statement_parser.py
Owner: Member 1 (EBNF Architect & Statement Parser)

Purpose:
    Implements EBNF statement rules (`program`, `stmt_sequence`, `statement`,
    `if_stmt`, `repeat_stmt`, `assign_stmt`, `read_stmt`, `write_stmt`),
    chains sequential statements via `.sibling`, and returns `ParseResult`.
"""

from models.ast_node import NodeKind, SyntaxTreeNode
from models.parse_result import ParseResult
from models.token import TokenType
from parser.expression_parser import ExpressionParser
from parser.parser_base import TinySyntaxError
from parser.text_serializer import TextTreeSerializer


class StatementParser(ExpressionParser):
    """Full TINY recursive-descent parser combining statements and expressions."""

    def parse(self) -> ParseResult:
        """
        Entry point called by MainWindow (Member 5).
        Parses `program -> stmt-sequence EOF` and returns a ParseResult.

        TODO (Member 1):
            1. Wrap parsing in `try ... except TinySyntaxError as exc:`.
            2. Call `root = self.parse_stmt_sequence()`.
            3. Enforce trailing-token check: `self.match(TokenType.EOF)` so any
               unexpected tokens after the program ends trigger a rejection.
            4. Generate `text_tree = TextTreeSerializer.serialize(root)`.
            5. Return `ParseResult.success(root=root, text_tree=text_tree)`.
            6. On `TinySyntaxError`, return `ParseResult.failure(str(exc))`.
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse")

    def parse_stmt_sequence(self) -> SyntaxTreeNode:
        """
        EBNF: stmt-sequence -> statement { ";" statement }

        TODO (Member 1):
            1. Parse `head = self.parse_statement()` and set `current = head`.
            2. While `self.current_token().type == TokenType.SEMICOLON`:
               - `self.match(TokenType.SEMICOLON)`
               - `next_stmt = self.parse_statement()`
               - Link horizontally: `current.sibling = next_stmt`
               - Advance `current = next_stmt`
            3. Return `head`.
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse_stmt_sequence")

    def parse_statement(self) -> SyntaxTreeNode:
        """
        EBNF: statement -> if-stmt | repeat-stmt | assign-stmt | read-stmt | write-stmt

        TODO (Member 1):
            Dispatch based on `self.current_token().type`:
              - TokenType.IF         -> self.parse_if_stmt()
              - TokenType.REPEAT     -> self.parse_repeat_stmt()
              - TokenType.IDENTIFIER -> self.parse_assign_stmt()
              - TokenType.READ       -> self.parse_read_stmt()
              - TokenType.WRITE      -> self.parse_write_stmt()
              - Anything else      -> raise TinySyntaxError with line number & found token.
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse_statement")

    def parse_if_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: if-stmt -> "if" exp "then" stmt-sequence "end"
        AST Node (Figure 3.9):
            - label: "if" (NodeKind.STATEMENT)
            - children: [condition_exp, then_stmt_seq]
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse_if_stmt")

    def parse_repeat_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: repeat-stmt -> "repeat" stmt-sequence "until" exp
        AST Node (Figure 3.9):
            - label: "repeat" (NodeKind.STATEMENT)
            - children: [body_stmt_seq, until_condition_exp]
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse_repeat_stmt")

    def parse_assign_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: assign-stmt -> IDENTIFIER ":=" exp
        AST Node (Figure 3.9):
            - label: f"assign\\n({ident_token.value})" (NodeKind.STATEMENT)
            - children: [rhs_exp]
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse_assign_stmt")

    def parse_read_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: read-stmt -> "read" IDENTIFIER
        AST Node (Figure 3.9):
            - label: f"read\\n({ident_token.value})" (NodeKind.STATEMENT)
            - children: []
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse_read_stmt")

    def parse_write_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: write-stmt -> "write" exp
        AST Node (Figure 3.9):
            - label: "write" (NodeKind.STATEMENT)
            - children: [output_exp]
        """
        raise NotImplementedError("TODO (Member 1): Implement StatementParser.parse_write_stmt")