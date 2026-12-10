"""
File: tests/mock_ast.py
Owners:
    - Member 2 (Expression Parser & AST Construction): Maintains node structure.
    - Member 4 (Tree Layout Engine) & Member 6 (TreeCanvas): Consumes this mock
      AST on Day 1 to test layout spacing and shape rendering before the parser
      is integrated.

Purpose:
    Provides a pre-built SyntaxTreeNode tree matching Figure 3.9 of the project
    specification (the factorial sample program).
"""

from models.ast_node import NodeKind, SyntaxTreeNode


def build_factorial_mock_ast() -> SyntaxTreeNode:
    """
    Constructs and returns the root `SyntaxTreeNode` for the TINY factorial program:
        read x;
        if 0 < x then
          fact := 1;
          repeat
            fact := fact * x;
            x := x - 1
          until x = 0;
          write fact
        end
    """
    # Top-level statement 1: read (x)
    read_node = SyntaxTreeNode(NodeKind.STATEMENT, "read\n(x)")

    # Top-level statement 2: if
    if_node = SyntaxTreeNode(NodeKind.STATEMENT, "if")
    read_node.sibling = if_node

    # Condition of `if`: op (<) with children const (0), id (x)
    cond_lt = SyntaxTreeNode(NodeKind.EXPRESSION, "op\n(<)")
    cond_lt.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "const\n(0)"))
    cond_lt.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(x)"))
    if_node.add_child(cond_lt)

    # Body statement 1 inside `if`: assign (fact) := const (1)
    assign_fact_init = SyntaxTreeNode(NodeKind.STATEMENT, "assign\n(fact)")
    assign_fact_init.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "const\n(1)"))
    if_node.add_child(assign_fact_init)

    # Body statement 2 inside `if`: repeat (sibling of assign_fact_init)
    repeat_node = SyntaxTreeNode(NodeKind.STATEMENT, "repeat")
    assign_fact_init.sibling = repeat_node

    # Repeat body statement 1: assign (fact) := id (fact) * id (x)
    assign_fact_mul = SyntaxTreeNode(NodeKind.STATEMENT, "assign\n(fact)")
    mul_op = SyntaxTreeNode(NodeKind.EXPRESSION, "op\n(*)")
    mul_op.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(fact)"))
    mul_op.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(x)"))
    assign_fact_mul.add_child(mul_op)

    # Repeat body statement 2: assign (x) := id (x) - const (1)
    assign_x_dec = SyntaxTreeNode(NodeKind.STATEMENT, "assign\n(x)")
    sub_op = SyntaxTreeNode(NodeKind.EXPRESSION, "op\n(-)")
    sub_op.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(x)"))
    sub_op.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "const\n(1)"))
    assign_x_dec.add_child(sub_op)

    assign_fact_mul.sibling = assign_x_dec
    repeat_node.add_child(assign_fact_mul)

    # Repeat until condition: op (=) with children id (x), const (0)
    until_eq = SyntaxTreeNode(NodeKind.EXPRESSION, "op\n(=)")
    until_eq.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(x)"))
    until_eq.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "const\n(0)"))
    repeat_node.add_child(until_eq)

    # Body statement 3 inside `if`: write id (fact) (sibling of repeat_node)
    write_node = SyntaxTreeNode(NodeKind.STATEMENT, "write")
    write_node.add_child(SyntaxTreeNode(NodeKind.EXPRESSION, "id\n(fact)"))
    repeat_node.sibling = write_node

    return read_node