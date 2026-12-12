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

    # ------------------------------------------------------------------ #
    # Helper: single place that builds statement nodes. If the constructor
    # of SyntaxTreeNode changes, only this
    # method needs to change.
    # ------------------------------------------------------------------ #
    @staticmethod
    def _stmt_node(label: str, children: list | None = None) -> SyntaxTreeNode:
        return SyntaxTreeNode(
            node_kind=NodeKind.STATEMENT,
            label=label,
            children=children if children is not None else [],
        )

    def parse(self) -> ParseResult:
        """
        Entry point called by MainWindow (Member 5).
        Parses `program -> stmt-sequence EOF` and returns a ParseResult.
        """
        try:
            root = self.parse_stmt_sequence()
            # Reject any garbage tokens left after the program ends.
            self.match(TokenType.EOF)
            text_tree = TextTreeSerializer.serialize(root)
            return ParseResult.success(root=root, text_tree=text_tree)
        except TinySyntaxError as exc:
            return ParseResult.failure(str(exc))

    def parse_stmt_sequence(self) -> SyntaxTreeNode:
        """EBNF: stmt-sequence -> statement { ";" statement }"""
        head = self.parse_statement()
        current = head
        while self.current_token().type == TokenType.SEMICOLON:
            self.match(TokenType.SEMICOLON)
            next_stmt = self.parse_statement()
            current.sibling = next_stmt  # horizontal link
            current = next_stmt
        return head

    def parse_statement(self) -> SyntaxTreeNode:
        """EBNF: statement -> if-stmt | repeat-stmt | assign-stmt | read-stmt | write-stmt"""
        token = self.current_token()
        kind = token.type

        if kind == TokenType.IF:
            return self.parse_if_stmt()
        if kind == TokenType.REPEAT:
            return self.parse_repeat_stmt()
        if kind == TokenType.IDENTIFIER:
            return self.parse_assign_stmt()
        if kind == TokenType.READ:
            return self.parse_read_stmt()
        if kind == TokenType.WRITE:
            return self.parse_write_stmt()

        raise TinySyntaxError(
            f"Syntax Error at line {token.line_number}: Expected a statement "
            f"(if, repeat, identifier, read or write), "
            f"found '{token.value}' ({token.type.value})."
        )

    def parse_if_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: if-stmt -> "if" exp "then" stmt-sequence "end"
        Node: "if" -> children [condition_exp, then_stmt_seq]
        """
        self.match(TokenType.IF)
        condition = self.parse_exp()
        self.match(TokenType.THEN)
        body = self.parse_stmt_sequence()
        self.match(TokenType.END)
        return self._stmt_node("if", [condition, body])

    def parse_repeat_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: repeat-stmt -> "repeat" stmt-sequence "until" exp
        Node: "repeat" -> children [body_stmt_seq, until_condition_exp]
        """
        self.match(TokenType.REPEAT)
        body = self.parse_stmt_sequence()
        self.match(TokenType.UNTIL)
        condition = self.parse_exp()
        return self._stmt_node("repeat", [body, condition])

    def parse_assign_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: assign-stmt -> IDENTIFIER ":=" exp
        Node: "assign\\n(<id>)" -> children [rhs_exp]
        """
        ident_token = self.match(TokenType.IDENTIFIER)
        self.match(TokenType.ASSIGN)
        rhs = self.parse_exp()
        return self._stmt_node(f"assign\n({ident_token.value})", [rhs])

    def parse_read_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: read-stmt -> "read" IDENTIFIER
        Node: "read\\n(<id>)" -> no children
        """
        self.match(TokenType.READ)
        ident_token = self.match(TokenType.IDENTIFIER)
        return self._stmt_node(f"read\n({ident_token.value})", [])

    def parse_write_stmt(self) -> SyntaxTreeNode:
        """
        EBNF: write-stmt -> "write" exp
        Node: "write" -> children [output_exp]
        """
        self.match(TokenType.WRITE)
        output = self.parse_exp()
        return self._stmt_node("write", [output])
