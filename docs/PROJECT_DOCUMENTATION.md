# TINY Language Recursive-Descent Parser

## Project Documentation

**Project:** CSE_439s_Parser_Project  
**Course:** Design of Compilers  
**Repository:** Mathew-Aziz/CSE_439s_Parser_Project  
**Implementation language:** Python 3  
**Desktop framework:** Tkinter

---

## 1. Project Overview

### 1.1 Title

**TINY Language Recursive-Descent Parser with Desktop Syntax-Tree Visualization**

### 1.2 Brief Description

This project implements a parser for a tokenized subset of the TINY programming language. TINY programs are represented as a sequence of token lines, where every line has the form:

```text
tokenvalue, tokentype
```

The application accepts manual token input or loads a text file containing these tokens. It validates the token stream, performs recursive-descent parsing, builds a syntax tree, and reports whether the complete input is accepted or rejected. A successful parse is visualized on a Tkinter canvas and can also be exported as an indented text tree.

The implementation is a parser project rather than a TINY interpreter: it does not execute TINY programs or evaluate them at runtime.

### 1.3 Objectives

1. Define and implement the TINY grammar from the project specification.
2. Convert tokenized input into typed `Token` objects.
3. Implement recursive-descent parsing for statements and expressions.
4. Build a left-child/right-sibling abstract syntax tree.
5. Preserve operator precedence and left associativity.
6. Reject malformed token streams, invalid syntax, and trailing tokens.
7. Provide clear desktop feedback for valid and invalid programs.
8. Render the syntax tree using statements as rectangles and expressions as ovals.
9. Support text-tree export and provide a Windows executable.
10. Automate parser, I/O, and layout checks with unit tests.

### 1.4 Implemented Features

| Feature | Status |
|---|---|
| Typed token loading from text | Implemented |
| UTF-8 file loading and saving | Implemented |
| Recursive-descent statement and expression parsing | Implemented |
| Operator precedence and left associativity | Implemented |
| Trailing-token rejection | Implemented |
| LCRS syntax-tree construction | Implemented |
| Indented text serialization | Implemented |
| Tkinter control panel and status feedback | Implemented |
| Synchronized line-number gutter for token input | Implemented |
| Canvas tree rendering | Implemented |
| Scrollbars and mouse-drag panning | Implemented |
| Tree zoom in/out and fit-to-view controls | Implemented |
| File and syntax error dialogs | Implemented |
| Automated parser/I/O/layout tests | Implemented |
| Windows standalone executable | Implemented and present |
| Execution/interpreter semantics | Not implemented |
| ELSE support | Not implemented / omitted by specification |

---

## 2. TINY Language Specification

### 2.1 Input Format

The application does not directly tokenize source text such as `read x`. Instead, the user supplies one token per line:

```text
read, READ
x, IDENTIFIER
;, SEMICOLON
```

Blank lines are ignored by `TokenStreamLoader`. Leading and trailing whitespace around the token value and token type is removed. Token types are case-sensitive.

The format is parsed using the final comma on each line:

```text
tokenvalue, tokentype
```

`TokenStreamLoader.load_from_text()` appends an internal `EOF` token after the last nonblank input line. The EOF is not accepted in the public allowed-token list.

### 2.2 Token Representation

`models/token.py` defines `TokenType` and `Token`:

- `TokenType`: exact string-valued enumeration for user-facing token types.
- `Token.value`: the text written on the token line.
- `Token.type`: a `TokenType` member.
- `Token.line_number`: one-based source line number used in error messages.
- `Token.__str__()`: produces a display string such as `'fact' (IDENTIFIER)`.

There are 19 user-facing token types plus the internal EOF sentinel:

| Token type | Example value |
|---|---|
| SEMICOLON | `;` |
| IF | `if` |
| THEN | `then` |
| END | `end` |
| REPEAT | `repeat` |
| UNTIL | `until` |
| IDENTIFIER | `x`, `fact` |
| ASSIGN | `:=` |
| READ | `read` |
| WRITE | `write` |
| LESSTHAN | `<` |
| EQUAL | `=` |
| PLUS | `+` |
| MINUS | `-` |
| MULT | `*` |
| DIV | `/` |
| OPENBRACKET | `(` |
| CLOSEDBRACKET | `)` |
| NUMBER | `0`, `1`, `10` |
| EOF | internal sentinel |

`ELSE` is intentionally absent.

### 2.3 Grammar

The maintained EBNF is in [TINY_EBNF.md](./TINY_EBNF.md). Its productions are:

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

The left-recursive forms present in some standard TINY specifications are represented here by iterative EBNF alternatives and loops. The grammar therefore supports:

- comparison at the lowest expression precedence;
- addition and subtraction as the next-precedence level;
- multiplication and division as the highest-precedence binary level;
- parenthesized expressions as factors.

### 2.4 Parsing Approach

The parser is recursive descent and uses inherited parser primitives:

- `ParserBase.current_token()` reads lookahead without consuming it.
- `ParserBase.advance()` consumes and advances the token cursor.
- `ParserBase.match(expected_type)` verifies and consumes a token.
- `ParserBase.error_message()` creates uniform syntax diagnostics.
- `ExpressionParser` implements expression rules.
- `StatementParser` extends `ExpressionParser` and implements statements and the parse entry point.

Operator loops in `parse_simple_exp()` and `parse_term()` build left-associated trees. For example, `b - c - d` becomes:

```text
op (-)
  op (-)
    id (b)
    id (c)
  id (d)
```

Multiplication and division bind more tightly than addition and subtraction. `parse_exp()` handles a comparison as an optional final operation between two simple expressions.

### 2.5 Expected Output

On success, `ParseResult` contains:

- `is_accepted = True`
- a syntax-tree root;
- no error message;
- an indented text representation.

On token-validation or syntax failure, `ParseResult` contains:

- `is_accepted = False`
- no root;
- a descriptive error message.

The GUI also converts that result into an ACCEPTED or REJECTED status banner.

---

## 3. System Architecture

### 3.1 Architecture Overview

The application is organized as a pipeline:

```text
Tkinter input/editor or text file
        |
        v
TokenStreamLoader + FileHandler
        |
        v
typed Token list
        |
        v
StatementParser / ExpressionParser
        |
        v
ParseResult + SyntaxTreeNode
        |
        +--> TextTreeSerializer -> exportable text
        |
        +--> TreeLayoutEngine -> LayoutNode and EdgeCoord data
                                      |
                                      v
                              TreeCanvas (Tkinter)
```

### 3.2 Directory Structure

| Path | Responsibility |
|---|---|
| `main.py` | Application entry point and Tk root initialization |
| `io_handler/` | Token-stream loading and file I/O |
| `models/` | Tokens, AST nodes, layout data, and parse result contracts |
| `parser/` | Recursive-descent parser and text-tree serialization |
| `layout/` | AST-to-geometry layout engine |
| `ui/` | Tkinter control panel, main window, canvas, and dialogs |
| `tests/` | Automated parser/I/O and layout tests |
| `samples/` | Valid and invalid token-stream examples |
| `docs/` | Grammar specification and project reports |
| `build/TINYparser.spec` | PyInstaller build configuration |
| `build/TINYparser/` | Generated PyInstaller analysis and build metadata |
| `dist/TinyParser.exe` | Built Windows GUI executable |

### 3.3 Module Responsibilities

| Module | Main responsibility |
|---|---|
| `models.token` | Token types and token values |
| `models.ast_node` | Shared AST node kind and left-child/right-sibling structure |
| `models.parse_result` | Standard success/failure return contract |
| `models.layout_node` | Drawing-neutral positioned-node and edge data |
| `io_handler.token_loader` | Token-line validation and EOF insertion |
| `io_handler.file_handler` | UTF-8 file reads and writes |
| `parser.parser_base` | Lookahead, match, consume, and error formatting |
| `parser.expression_parser` | Expression grammar and expression AST construction |
| `parser.statement_parser` | Statement grammar, sibling chains, parse entry point |
| `parser.text_serializer` | Indented text-tree conversion |
| `layout.tree_layout_engine` | Geometry computation for nodes and edges |
| `ui.control_panel` | Input editor, buttons, and status banner |
| `ui.tree_canvas` | Scrollable canvas rendering and panning |
| `ui.error_dialog` | Standard Tkinter message dialogs |
| `ui.main_window` | Workflow orchestration and component communication |

---

## 4. Component Implementation

### 4.1 Tokenization and Token-Stream Loading

**Purpose:** Convert the project’s textual token format into a validated list of `Token` objects.

**Implementation:** `io_handler/token_loader.py`

Important methods:

- `TokenStreamLoader.load_from_text(raw_text)`
- `TokenStreamLoader._parse_line(line, line_number)`
- `TokenValidationError`

Responsibilities:

- reject `None`, whitespace-only, or empty input;
- require exactly a token value and token type separated on a line containing a comma;
- validate the token type against `TokenType`;
- preserve source line numbers;
- append `EOF`.

Line parsing uses `rsplit(",", 1)`, so comma characters are not specially supported in token values. The accepted public type names are the uppercase `TokenType.value` strings.

Invalid examples include unknown types, missing commas, missing values, and lowercase type names.

### 4.2 File Handling

**Purpose:** Provide a guarded interface for loading token files and exporting syntax trees.

**Implementation:** `io_handler/file_handler.py`

Important methods:

- `FileHandler.read_text_file(file_path)`
- `FileHandler.write_text_file(file_path, content)`
- `FileIOError`

The implementation verifies that a path is supplied, exists, and is a file. Text is decoded and written as UTF-8. Empty files and invalid UTF-8 are rejected on read. OS read/write errors are wrapped as `FileIOError`.

`MainWindow` converts these exceptions into status messages and modal error dialogs.

### 4.3 Parser Foundation

**Purpose:** Provide shared lookahead and token matching.

**Implementation:** `parser/parser_base.py`

Important methods:

- `ParserBase.current_token()`
- `ParserBase.advance()`
- `ParserBase.match(expected_type)`
- `ParserBase.error_message(expected, token)`

The parser raises `TinySyntaxError` for grammar violations. The message identifies the line, expected token type, found value, and found token type.

### 4.4 Statement Parsing

**Purpose:** Parse the TINY statement grammar and complete program entry rule.

**Implementation:** `parser/statement_parser.py`

Important methods:

- `parse()`
- `parse_stmt_sequence()`
- `parse_statement()`
- `parse_if_stmt()`
- `parse_repeat_stmt()`
- `parse_assign_stmt()`
- `parse_read_stmt()`
- `parse_write_stmt()`
- `_stmt_node()`

Statements are built as `NodeKind.STATEMENT` nodes. Sequential statements are connected through `sibling` rather than by an additional child list.

The `IF` structure contains the condition and body as children. The `REPEAT` structure contains the body and until-condition as children. Assignment nodes hold the right-hand expression as a child.

`parse()` first parses the statement sequence, then requires EOF. This final match is how trailing tokens are rejected.

### 4.5 Expression Parsing

**Purpose:** Parse expressions while maintaining precedence and associativity.

**Implementation:** `parser/expression_parser.py`

Important methods:

- `parse_exp()`
- `parse_simple_exp()`
- `parse_term()`
- `parse_factor()`
- `_op_node()`

Factors are parentheses, numbers, or identifiers. Numbers become `const\n(value)` nodes and identifiers become `id\n(value)` nodes. Binary operators become `op\n(operator)` nodes with left and right children.

The loops in `parse_simple_exp()` and `parse_term()` form left-associated expression trees. Parentheses are parsed and the inner expression is returned, which means parentheses control grouping but do not create a separate AST node.

### 4.6 Syntax-Tree Representation

**Purpose:** Represent parsed statements and expressions independently of Tkinter.

**Implementation:** `models/ast_node.py`

`SyntaxTreeNode` contains:

- `node_kind`: `STATEMENT` or `EXPRESSION`;
- `label`: display text, possibly with a newline;
- `children`: structural downward nodes;
- `sibling`: next statement in the same sequence.

This is a left-child/right-sibling representation. For example, a top-level read and IF are siblings, while an IF condition and body are children.

`ParseResult` in `models/parse_result.py` carries success/failure status, AST root, error text, and serialized text.

### 4.7 Text-Tree Export

**Purpose:** Produce a line-oriented, indented text tree.

**Implementation:** `parser/text_serializer.py`

`TextTreeSerializer.serialize(root)` walks the sibling chain at the current indentation and recursively walks children one level deeper. Labels are normalized by replacing newline characters with spaces.

The GUI stores the serialized result after every successful parse. Export is unavailable until a successful parse is current. Editing or clearing input invalidates the stored export data.

### 4.8 Tree Layout Engine

**Purpose:** Convert a logical AST into drawing coordinates without using Tkinter.

**Implementation:** `layout/tree_layout_engine.py`

Important methods:

- `TreeLayoutEngine.compute(root)`
- `_self_span(node)`
- `_measure_chain_width(node)`
- `_place_chain(...)`

The layout constants are:

- node width: 92 pixels;
- node height: 48 pixels;
- horizontal gap: 36 pixels;
- vertical parent-child distance: 80 pixels;
- outer padding: 50 pixels.

The engine makes two passes:

1. Measuring pass: calculates reserved horizontal widths for nodes and sibling chains.
2. Placement pass: assigns node centers and child positions.

Children are centered under their parent. Siblings are placed on the same row and linked horizontally. The engine adds 50 pixels of padding around the final bounding region and sets canvas width and height accordingly.

The layout result uses `LayoutNode` and `EdgeCoord` data, keeping geometry separate from rendering.

### 4.9 Desktop Main Window

**Purpose:** Coordinate the GUI, parser, layout engine, and file operations.

**Implementation:** `ui/main_window.py`

Important methods:

- `handle_load_file()`
- `handle_parse()`
- `handle_clear()`
- `handle_export_text()`
- `_invalidate_parse_result()`
- `_handle_input_modified()`

The main window:

- creates a horizontal split pane;
- connects the left control panel and right canvas;
- invalidates prior parse state whenever input changes;
- loads token files;
- invokes token validation and parser;
- calculates layout after successful parsing;
- clears or redraws the canvas.

The window is initialized by `main.py` at 1100×700 pixels with a 1000×650 minimum size.

### 4.10 Control Panel

**Purpose:** Present token input, actions, and parse status.

**Implementation:** `ui/control_panel.py`

The panel contains:

- a token-editor text box with vertical and horizontal scrollbars;
- a read-only line-number gutter that refreshes as the input changes;
- vertical scrolling synchronized between the editor, gutter, and scrollbar;
- Undo support provided by Tkinter;
- Load File;
- Parse;
- Clear;
- Export Text;
- a status banner.

Status states:

- `READY`: neutral gray;
- `ACCEPTED`: green;
- `REJECTED`: red.

Any manual edit invalidates the previous accepted parse and resets status.

### 4.11 Canvas Rendering

**Purpose:** Render layout data on a scrollable Tkinter canvas.

**Implementation:** `ui/tree_canvas.py`

Important methods:

- `_build_canvas()`
- `render_layout(layout)`
- `fit_to_view()`
- `zoom_in()` / `zoom_out()`
- `clear()`
- `_start_pan()`
- `_continue_pan()`
- `_mouse_wheel()`

Rendering behavior:

- statement nodes use blue-filled rectangles;
- expression nodes use tan-filled ovals;
- edges use thin dark lines;
- labels are centered in bold text;
- horizontal and vertical scrollbars control the scroll region.
- **Fit**, **+**, and **-** toolbar buttons fit the whole tree or adjust zoom.
- Zoom is clamped between 0.05× and 4×; rendering and scroll-region dimensions
  scale with the current zoom.

Click-and-drag with the left mouse button pans the canvas. The mouse wheel currently calls horizontal canvas scrolling.

### 4.12 Error Handling

**Purpose:** Show consistent modal feedback.

**Implementation:** `ui/error_dialog.py`

Dialogs are grouped into file I/O, invalid token stream, syntax error, and informational categories. The control-panel status is updated before the dialog is shown for file, validation, and syntax failures.

---

## 5. User Interface and Application Workflow

### 5.1 Startup

`main.py` creates a `tk.Tk` root. Initialization failures are reported to stderr and the application does not start when Tk cannot initialize.

The title is **TINY Language Recursive-Descent Parser**. The main window is a split pane with a token-input control panel on the left and syntax-tree canvas on the right.

### 5.2 Manual Token Input

The user enters token lines in the left text box, for example:

```text
read, READ
x, IDENTIFIER
```

Pressing **Parse** sends the text to `TokenStreamLoader`, then to `StatementParser`.

### 5.3 Loading Token Files

**Load File** opens a Windows file dialog for text files. A successfully read UTF-8 file replaces the editor contents. Errors leave the workspace in a rejected/error state and show a file-I/O dialog.

### 5.4 Parsing and Validation

Parsing has two stages:

1. token-stream validation;
2. recursive-descent syntax parsing.

Malformed input is validated before parsing. Valid token streams with invalid grammar are rejected by `StatementParser`.

### 5.5 Status Feedback

The left panel displays:

- `ACCEPTED: Valid TINY program.`;
- `REJECTED: <detailed token or syntax error>`;
- `READY` after editing or clearing.

Syntax and validation failures also open a modal dialog.

### 5.6 Visualization

After acceptance, `TreeLayoutEngine` creates a layout and `TreeCanvas.render_layout()` draws the tree. Statement nodes are rectangles, expression nodes are ovals, and edges connect them. Use **Fit** to show the whole tree or **+** and **-** to zoom in and out.

### 5.7 Clearing

**Clear** empties the token editor, removes canvas items, resets status to READY, and invalidates stored parse/export data.

### 5.8 Export

**Export Text** saves the indented representation from the most recent successful parse. It requires a new save-path selection. It does not export the canvas image or raw input.

### 5.9 Screenshots

No screenshots or image artifacts are present in the repository at the time of this documentation. Therefore, no screenshots are included or inferred.

---

## 6. Syntax Tree Visualization

### 6.1 Node Types

Statement nodes use `NodeKind.STATEMENT` and are drawn as rectangles:

- `if`
- `repeat`
- `assign\n(<identifier>)`
- `read\n(<identifier>)`
- `write`

Expression nodes use `NodeKind.EXPRESSION` and are drawn as ovals:

- `op\n(<operator>)`
- `const\n(<number>)`
- `id\n(<identifier>)`

### 6.2 Edges

Two edge types are represented:

- child edges, for downward AST connections;
- sibling edges, for horizontal statement-sequence connections.

Sibling links are marked by `EdgeCoord.is_sibling = True`; child links have the default value `False`.

### 6.3 Layout Algorithm

`TreeLayoutEngine` processes left-child/right-sibling chains:

1. `_self_span()` reserves width for a node or its complete child block.
2. `_measure_chain_width()` sums the width of a node and sibling chain.
3. `_place_chain()` centers each node above its child block.
4. Sibling chains are placed horizontally at the same Y coordinate.
5. Children are placed below on the next Y coordinate.
6. Bounding values determine the scroll-region dimensions.

The layout is not a force-directed graph and does not use a general reflow algorithm. It is a deterministic, recursive reserved-span layout.

### 6.4 Scrolling and Panning

The canvas sets a Tkinter `scrollregion` based on layout bounds plus padding. Horizontal and vertical scrollbars expose parts of large trees. **Fit** scales the complete tree to the available canvas area, while **+** and **-** change its scale from 0.05× to 4×. The scroll region is recalculated at each zoom level. The canvas also supports left-button click-and-drag panning. The mouse wheel is wired to horizontal scrolling.

---

## 7. Testing and Quality Assurance

### 7.1 Test Framework

Tests use Python’s built-in `unittest` framework. No external pytest dependency is declared.

Run all tests from the repository root:

```powershell
python -m unittest discover -s tests
```

Verbose execution:

```powershell
python -m unittest discover -s tests -v
```

### 7.2 Test Organization

| Test file | Coverage |
|---|---|
| `tests/test_io_and_parser.py` | Token loading, factorial/nested samples, invalid syntax, precedence, associativity, trailing tokens |
| `tests/test_layout.py` | Positive bounds, overlap, nested layout, edges, empty/single-node layouts |
| `tests/mock_ast.py` | Mock factorial AST for layout testing |

### 7.3 Complete Execution Result

Executed on Python 3.13.15:

```text
Ran 15 tests in 0.002s

OK
```

All 15 tests passed. No tests were skipped by that run.

### 7.4 Parser and I/O Coverage

Passed tests include:

- valid factorial sample;
- nested IF/REPEAT sample;
- invalid syntax sample;
- empty input rejection;
- lowercase token-type rejection;
- missing comma rejection;
- trailing token rejection;
- missing IF END rejection;
- missing REPEAT UNTIL rejection.

### 7.5 Operator Tests

Passed tests confirm:

- multiplication binds more tightly than addition;
- repeated subtraction is left-associated;
- expression roots and child labels match the intended AST structure.

### 7.6 Layout Tests

Passed tests confirm:

- factorial mock nodes do not overlap pairwise;
- nested layout nodes stay within positive canvas bounds;
- edges exist and nested layouts contain the expected node count;
- empty layout has safe positive bounds;
- a single node is placed within the layout bounds.

### 7.7 Verification Status

| Area | Status |
|---|---|
| Automated unit tests | Passed |
| Parser/I/O tests | Passed |
| Operator precedence/associativity | Passed |
| Invalid token and syntax rejection | Passed |
| Trailing token rejection | Passed |
| Layout overlap tests | Passed |
| GUI end-to-end interaction | Launch-verified on the development Windows machine; no automated UI test suite |
| Executable launch | Verified as running briefly on the development Windows machine |
| Deployment on a separate Python-free Windows machine | Not yet verified |

---

## 8. Packaging and Deployment

### 8.1 Python and Dependencies

Required runtime for source execution:

- Python 3;
- Tkinter, normally supplied with standard Python installations on Windows;
- no third-party runtime packages are used by the application itself.

The requirements file declares:

```text
pyinstaller>=6.0,<7
```

This environment verified PyInstaller 6.22.3.

### 8.2 PyInstaller Configuration

The spec is [build/TINYparser.spec](../build/TINYparser.spec). It is not named exactly `TinyParser.spec` in the filesystem: the actual file is `TINYparser.spec`.

The configuration:

- entry point: `main.py`;
- project root: parent directory of `build`;
- data bundle: `samples` directory;
- executable name: `TinyParser`;
- console mode: disabled;
- UPX: enabled;
- target architecture: current build environment;
- signing: none;
- entitlements: none.

### 8.3 Build Procedure

From the repository root:

```powershell
pyinstaller --clean build/TINYparser.spec
```

The spec places the executable in `dist/TinyParser.exe` in the standard PyInstaller output layout.

### 8.4 Output and Verification

The executable is present at:

```text
dist/TinyParser.exe
```

Verified file size after rebuilding with the current UI features: 10,436,424 bytes.

The rebuilt executable launched and remained running during a two-second check on the development Windows system. Because GUI interaction was not scripted, this is a launch check rather than a full end-to-end executable test.

The repository `.gitignore` ignores `dist/`, so the executable is a local deployment artifact unless the LMS submission copy includes it explicitly.

### 8.5 Deployment Limitations

- Windows-only verification has been performed; no macOS or Linux executable is provided.
- The repository does not document a code-signing certificate.
- A second-machine, no-Python-Windows test is not recorded.
- PyInstaller warnings include platform-specific modules that the one-file bootloader may report as missing, but they are not evidence of missing application functionality.
- Tkinter is normally part of Windows Python distributions, but packaged GUI behavior should still be tested on the target Windows environment.

---

## 9. Sample Inputs and Outputs

### 9.1 Factorial Program

File: `samples/factorial_tokens.txt`

This sample demonstrates:

- sequential statements;
- a read statement;
- an IF condition;
- an assignment;
- a nested REPEAT;
- an until condition;
- a write statement.

It represents:

```text
read x;
if 0 < x then
  fact := 1;
  repeat
    fact := fact * x;
    x := x - 1
  until x = 0;
  write fact
end
```

Actual parser output:

```text
accepted=True

read (x)
if
  op (<)
    const (0)
    id (x)
  assign (fact)
    const (1)
  repeat
    assign (fact)
      op (*)
        id (fact)
        id (x)
    assign (x)
      op (-)
        id (x)
        const (1)
    op (=)
      id (x)
      const (0)
  write
    id (fact)
```

The automated test asserts the root is `read\n(x)` and that its sibling is `if`.

### 9.2 Nested IF and REPEAT

File: `samples/nested_if_repeat.txt`

This sample demonstrates nested statements and more complex expressions:

- two read statements;
- an IF with an identifier comparison;
- a REPEAT body containing assignments;
- a parenthesized expression;
- multiplication and division;
- expression precedence at the final write.

Actual parser status: accepted.

Actual text tree:

```text
read (a)
read (b)
if
  op (<)
    id (a)
    id (b)
  repeat
    assign (a)
      op (+)
        id (a)
        const (1)
    assign (b)
      op (/)
        op (+)
          id (a)
          id (b)
        const (2)
    op (=)
      id (a)
      id (b)
write
  op (+)
    id (a)
    op (*)
      id (b)
      const (2)
```

### 9.3 Invalid Syntax

File: `samples/invalid_syntax.txt`

The IF condition is followed immediately by assignment, with no `then` token:

```text
read, READ
x, IDENTIFIER
;, SEMICOLON
if, IF
0, NUMBER
<, LESSTHAN
x, IDENTIFIER
fact, IDENTIFIER
:=, ASSIGN
1, NUMBER
end, END
```

Actual parser result:

```text
accepted=False

Syntax Error at line 8: Expected 'THEN', found 'fact' (IDENTIFIER).
```

This example demonstrates rejection and a line-numbered diagnostic.

---

## 10. Project Deliverables

| Deliverable | Location / evidence | Status |
|---|---|---|
| Source code | Repository root and module directories | Complete |
| Desktop GUI | `main.py`, `ui/` | Implemented |
| Windows executable | `dist/TinyParser.exe` | Built and launch-checked |
| Automated tests | `tests/` | Implemented |
| Factorial sample | `samples/factorial_tokens.txt` | Available |
| Nested sample | `samples/nested_if_repeat.txt` | Available |
| Invalid sample | `samples/invalid_syntax.txt` | Available |
| Grammar documentation | `docs/TINY_EBNF.md` | Available |
| Existing report document | `docs/TINY_Parser_Report.docx` | Available |
| This comprehensive report | `docs/PROJECT_DOCUMENTATION.md` | Complete |
| PyInstaller spec | `build/TINYparser.spec` | Available |

The executable and generated build metadata are build products. Generated build folders should be rebuilt when source files change.

---

## 11. Team Contributions

The repository identifies the following Git contributor identities:

- Mathew-Aziz
- Radwa981
- Nouran Rayan
- Andrew417
- Hanyaibrahim
- Martin-Amgad

The source comments define functional ownership as **Member 1 through Member 6**, but they do not contain a complete table mapping every Git identity to every member number. Therefore, the source can support module ownership and Git evidence, but it is not accurate to claim an undocumented person-to-member-number mapping.

The following responsibilities are confirmed by source comments and implementation locations:

| Area | Responsibility | Repository evidence |
|---|---|---|
| EBNF and statement parser | Grammar, statement methods, parser integration | `docs/TINY_EBNF.md`; `models/parse_result.py`; `parser/parser_base.py`; `parser/statement_parser.py` |
| Expression parser and AST construction | Expression precedence, left associativity, text serialization | `parser/expression_parser.py`; `parser/text_serializer.py`; `models/ast_node.py` |
| Token ingestion and I/O | Token enumeration/loading, file reads/writes | `models/token.py`; `io_handler/` |
| Layout engine | Geometry, node/edge layout, layout contracts | `layout/tree_layout_engine.py`; `models/layout_node.py` |
| Desktop integration and GUI | Control panel, main window, canvas, dialogs | `ui/main_window.py`; `ui/control_panel.py`; `ui/tree_canvas.py`; `ui/error_dialog.py` |
| Canvas, QA, and packaging | Canvas implementation, tests, PyInstaller configuration | `ui/tree_canvas.py`; `tests/`; `build/TINYparser.spec`; `dist/TinyParser.exe` |

Git history also shows implementation commits by Martin-Amgad for the main window/control panel, canvas rendering, and packaging; by Radwa981 and Nouran Rayan for parser work; by Andrew417 for token I/O work; and by Hanyaibrahim for layout work. These are confirmed attribution records for source changes, not a complete claim of all team responsibilities.

---

## 12. Known Limitations and Future Improvements

### 12.1 Implemented but Limited

- The GUI accepts typed token representation rather than raw TINY source text.
- Only 19 public token types are defined; ELSE is intentionally omitted.
- Operator parentheses are semantic grouping controls and do not produce a factor-grouping AST node.
- The text-tree exporter exports only indented text, not a canvas image.
- Mouse-wheel handling is horizontal, while drag panning is available in both dimensions.
- The layout engine does not add special labels for sibling ordering beyond rendered horizontal links.
- No automated screenshot or GUI test framework is included.

### 12.2 Known Deployment Limitations

- A separate clean-Windows, no-Python executable test is pending.
- The executable is ignored from Git by `dist/` and may need explicit inclusion in LMS submission packaging.
- No code signing or installer is included.
- The PyInstaller build is tied to the development Python/platform environment.

### 12.3 Potential Improvements

1. Add a lexical scanner that converts raw TINY source text into tokens.
2. Add ELSE support only if it is also adopted by the language specification.
3. Add automatic vertical mouse-wheel scrolling.
4. Add an in-app text-tree preview alongside export.
5. Add automated Tkinter UI tests.
6. Improve layout labels and edge routing for deeply nested trees.
7. Add an installer and code signing.
8. Pin an exact PyInstaller and Python version for reproducible builds.
9. Add a clean-machine deployment checklist and recorded second-machine verification.
10. Add export of PNG/SVG syntax-tree images.
11. Replace TODO comments that remain in source with explicit finalized implementation notes.

### 12.4 Pending Verification

The following items are not claimed as completed:

- end-to-end GUI automation;
- no-Python-machine executable launch;
- macOS/Linux deployment;
- interpreter/execution semantics;
- raw source-text lexing;
- screenshot evidence;
- complete person-to-member attribution table.
