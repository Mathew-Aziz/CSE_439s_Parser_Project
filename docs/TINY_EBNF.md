# TINY Language Grammar Specification (EBNF)

* **Primary Owner:** Member 1 (EBNF Architect & Statement Parser)
* **Co-Reviewer:** Member 2 (Expression Parser & AST Construction)

---

## 1. EBNF Production Rules (Left-Recursion Eliminated)

Standard TINY BNF rules (from Kenneth Louden's *Compiler Construction*) use left recursion for `stmt-sequence`, `simple-exp`, and `term`. Below is the equivalent **EBNF** form used by our recursive-descent parser:

```ebnf
program        -> stmt-sequence EOF

stmt-sequence  -> statement { ";" statement }

statement      -> if-stmt
                | repeat-stmt
                | assign-stmt
                | read-stmt
                | write-stmt

if-stmt        -> "if" exp "then" stmt-sequence "end"
repeat-stmt    -> "repeat" stmt-sequence "until" exp
assign-stmt    -> IDENTIFIER ":=" exp
read-stmt      -> "read" IDENTIFIER
write-stmt     -> "write" exp

exp            -> simple-exp [ comparison-op simple-exp ]
comparison-op  -> "<" | "="

simple-exp     -> term { addop term }
addop          -> "+" | "-"

term           -> factor { mulop factor }
mulop          -> "*" | "/"

factor         -> "(" exp ")"
                | NUMBER
                | IDENTIFIER
```
