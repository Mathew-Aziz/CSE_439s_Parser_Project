"""
File: parser/expression_parser.py
Owner: Member 2 (Expression Parser & AST Construction)

Purpose:
    Implements EBNF expression rules (`exp`, `simple_exp`, `term`, `factor`)
    and constructs `NodeKind.EXPRESSION` AST nodes matching Figure 3.9:
      - Operator node:   label = f"op\\n({op_symbol})"
      - Constant node:   label = f"const\\n({number_val})"
      - Identifier node: label = f"id\\n({ident_name})"
"""

from models.ast_node import NodeKind, SyntaxTreeNode
from models.token import TokenType
from parser.parser_base import ParserBase, TinySyntaxError


class ExpressionParser(ParserBase):
    """Recursive-descent parser for TINY expressions and operator precedence."""

    @staticmethod
    def _op_node(op: str, left: SyntaxTreeNode, right: SyntaxTreeNode) -> SyntaxTreeNode:
        """Builds a binary `op\\n(<op>)` node with [left, right] children."""
        node = SyntaxTreeNode(NodeKind.EXPRESSION, f"op\n({op})")
        node.add_child(left)
        node.add_child(right)
        return node

    def parse_exp(self) -> SyntaxTreeNode:
        """
        EBNF: exp -> simple-exp [ comparison-op simple-exp ]
              comparison-op -> "<" | "="

        TODO (Member 2):
            1. Parse `left = self.parse_simple_exp()`.
            2. If `self.current_token().type` is `TokenType.LESSTHAN` or `TokenType.EQUAL`:
               - Consume operator token (`op_tok = self.advance()`).
               - Parse `right = self.parse_simple_exp()`.
               - Create `op_node = SyntaxTreeNode(NodeKind.EXPRESSION, f"op\\n({op_tok.value})")`.
               - Attach `left` and `right` via `op_node.add_child(...)` and return `op_node`.
            3. Otherwise, return `left`.
        """
        left = self.parse_simple_exp()
        if self.current_token().type in (TokenType.LESSTHAN, TokenType.EQUAL):
            op_tok = self.advance()
            right = self.parse_simple_exp()
            return self._op_node(op_tok.value, left, right)
        return left

    def parse_simple_exp(self) -> SyntaxTreeNode:
        """
        EBNF: simple-exp -> term { addop term }
              addop -> "+" | "-"

        TODO (Member 2):
            1. Parse `node = self.parse_term()`.
            2. Loop `while self.current_token().type in (TokenType.PLUS, TokenType.MINUS):`
               (MUST use a while loop, not right-recursion, to preserve left associativity!)
               - Consume `op_tok = self.advance()`.
               - Parse `right = self.parse_term()`.
               - Wrap `(node, right)` under a new `op\\n({op_tok.value})` node and reassign `node`.
            3. Return `node`.
        """
        node = self.parse_term()
        while self.current_token().type in (TokenType.PLUS, TokenType.MINUS):
            op_tok = self.advance()
            right = self.parse_term()
            node = self._op_node(op_tok.value, node, right)
        return node

    def parse_term(self) -> SyntaxTreeNode:
        """
        EBNF: term -> factor { mulop factor }
              mulop -> "*" | "/"

        TODO (Member 2):
            1. Parse `node = self.parse_factor()`.
            2. Loop `while self.current_token().type in (TokenType.MULT, TokenType.DIV):`
               - Consume `op_tok = self.advance()`.
               - Parse `right = self.parse_factor()`.
               - Wrap `(node, right)` under a new `op\\n({op_tok.value})` node and reassign `node`.
            3. Return `node`.
        """
        node = self.parse_factor()
        while self.current_token().type in (TokenType.MULT, TokenType.DIV):
            op_tok = self.advance()
            right = self.parse_factor()
            node = self._op_node(op_tok.value, node, right)
        return node

    def parse_factor(self) -> SyntaxTreeNode:
        """
        EBNF: factor -> "(" exp ")" | NUMBER | IDENTIFIER

        TODO (Member 2):
            1. Inspect `tok = self.current_token()`.
            2. If `tok.type == TokenType.OPENBRACKET`:
               - `self.match(TokenType.OPENBRACKET)`
               - `inner = self.parse_exp()`
               - `self.match(TokenType.CLOSEDBRACKET)`
               - Return `inner`.
            3. If `tok.type == TokenType.NUMBER`:
               - `self.advance()`
               - Return `SyntaxTreeNode(NodeKind.EXPRESSION, f"const\\n({tok.value})")`.
            4. If `tok.type == TokenType.IDENTIFIER`:
               - `self.advance()`
               - Return `SyntaxTreeNode(NodeKind.EXPRESSION, f"id\\n({tok.value})")`.
            5. Otherwise, raise `TinySyntaxError` indicating an unexpected token in factor
               with `tok.line_number`.
        """
        tok = self.current_token()
        if tok.type == TokenType.OPENBRACKET:
            self.match(TokenType.OPENBRACKET)
            inner = self.parse_exp()
            self.match(TokenType.CLOSEDBRACKET)
            return inner
        if tok.type == TokenType.NUMBER:
            self.advance()
            return SyntaxTreeNode(NodeKind.EXPRESSION, f"const\n({tok.value})")
        if tok.type == TokenType.IDENTIFIER:
            self.advance()
            return SyntaxTreeNode(NodeKind.EXPRESSION, f"id\n({tok.value})")
        raise TinySyntaxError(
            f"Syntax Error at line {tok.line_number}: Expected an expression "
            f"('(', number or identifier), found '{tok.value}' ({tok.type.value})."
        )