# Juan-Studio-Code (`FP-Compilers`) — Modular Compiler & IDE (Phase 4)

This project implements a modular compiler in Python for a C/C++-like language (`.jpp` extension), integrated into a custom Integrated Development Environment (IDE) built with **PySide6**. The system covers lexical, syntax, and semantic analysis (Phases 1–3) through **three-address intermediate code generation, Tiny Machine (TM) object code generation, and execution in an integrated TM simulator** (Phase 4).

---

## Core Features

### Compiler Engine (`compiler/`)

* **Unified Pipeline Orchestrator (`compiler/pipeline.py`):**
  * `CompilerPipeline`: executes the compilation flow across configurable stages (`'lexical'`, `'syntactic'`, `'semantic'`, `'full'`).
  * `CompilationResult` and `CompilerDiagnostic`: encapsulate tokens, the AST, the symbol table, structured diagnostics, and generated artifact paths.
  * `clear_stale_artifacts`: removes stale `intermedio.ci` and `programa.tm` files whenever an earlier stage fails so invalid builds cannot be executed.
* **Phase 1 — Lexical Analysis (`compiler/lexical_analyzer/`):**
  * `SCANNER` (`SCAN.py`) implemented as a Deterministic Finite Automaton (DFA) for single-pass lexing, comment skipping, and lexical error reporting, backed by definitions in `GLOBALS.py`.
* **Phase 2 — Syntax Analysis (`compiler/syntax_analyzer/`):**
  * `Parser` (`analizador_sintactico.py`) using recursive descent (LL(1)) with panic-mode error recovery and Abstract Syntax Tree construction (`ASTNode` in `ASTNode.py`).
* **Phase 3 — Semantic Analysis (`compiler/semantic_analyzer/`):**
  * `SemanticAnalyzer` (`semantic_analyzer.py`) and `SymbolTable` / `Symbol` (`symbol_table.py`) for type checking, scope management, declaration validation, and semantic attribute annotation on the AST.
* **Phase 4 — Intermediate & Object Code Generation (`compiler/code_generator/`):**
  * **Intermediate Code (`intermedio.py`):** `IntermediateCodeGenerator` and `generar_codigo_intermedio` translate the annotated AST into three-address code saved to `compiler_output/intermedio.ci`.
  * **TM Emitter (`code.py`):** `TMCodeEmitter` emits Tiny Machine instructions using the register conventions `ac=0`, `ac1=1`, `gp=5`, `mp=6`, `pc=7` and fixed-point representation for `float` values (`FLOAT_SCALE = 10000`).
  * **Object Code Generator (`cgen.py`):** `TMCodeGenerator` and `codeGen` generate Tiny Machine assembly saved to `compiler_output/programa.tm`.
* **Tiny Machine Simulator (`compiler/tm_simulator/`):**
  * `TMSimulator`, `Instruction`, `StepResult`, and `run_tm_file` (`tm_simulator.py`) execute `.tm` programs with standard I/O and fixed-point support, including CLI execution via `python -m compiler.tm_simulator` (`__main__.py`).

### Integrated Development Environment (`ide/`)

* **UI Orchestrator (`ide/core/widget.py`):** `Widget` manages the main layout, toolbar actions, editor synchronization to disk, and analysis result panels.
* **Asynchronous Compilation (`ide/core/compiler_worker.py`):** `CompilationWorker` (`QThread`) runs `CompilerPipeline` in the background with cancellation support (`cancel`, `is_cancelled`) to keep the UI responsive.
* **Terminal & Execution Manager (`ide/managers/terminalManager.py`):** `TerminalManager` manages the output tabs (lexical, syntactic, semantic, symbol table, intermediate code, errors, and interactive terminal):
  * `execute_intermediate`: compiles with `target_stage='full'` and displays the generated three-address code.
  * `execute_run` and `_launch_tm_execution`: compile the program and launch `compiler/tm_simulator/tm_simulator.py` via `QProcess` attached to the IDE's interactive terminal.
  * `execute_silent_compilation`: refreshes compilation results silently when opening or saving files.
* **Editor & Visualization Tools (`ide/components/`, `ide/managers/`):** dynamic syntax highlighting, floating search and replace, file tree explorer (`treeManager.py`), jump-to-error navigation, and text/HTML AST visualization (`ast_view.html`).

---

## Project Structure

```text
FP-Compilers/
├── README.md                                   # Project technical documentation
└── Juan-Studio-Code/
    ├── main.py                                 # Unified IDE entry point
    ├── requirements.txt                        # Project dependencies (PySide6, pytest)
    ├── pyproject.toml                          # PySide6 project configuration
    ├── example1.jpp                            # Sample source program
    ├── prueba.jpp                              # Test source program
    │
    ├── compiler/                               # Modular compiler engine
    │   ├── pipeline.py                         # CompilerPipeline, CompilationResult, CompilerDiagnostic
    │   ├── lexical_analyzer/                   # Phase 1: SCANNER (SCAN.py) & GLOBALS.py
    │   ├── syntax_analyzer/                    # Phase 2: Parser & ASTNode
    │   ├── semantic_analyzer/                  # Phase 3: SemanticAnalyzer & SymbolTable
    │   ├── code_generator/                     # Phase 4: intermedio.py, code.py, cgen.py
    │   └── tm_simulator/                       # Tiny Machine simulator (tm_simulator.py, __main__.py)
    │
    ├── ide/                                    # PySide6 Graphical User Interface
    │   ├── core/                               # Widget, CompilationWorker, shortcuts, ui_form
    │   ├── managers/                           # TerminalManager, codeEditorManager, treeManager
    │   ├── components/                         # Highlighter, search/replace, interactive terminal, AST viewers
    │   ├── resources/                          # form.ui, style.qss, logoJSC
    │   └── icons/                              # SVG UI icons
    │
    ├── compiler_output/                        # Generated compilation artifacts
    │   └── .gitkeep
    │
    ├── tests/                                  # Automated pytest suite
    │   ├── conftest.py
    │   ├── test_compiler_suite.py
    │   ├── test_grupo5.py
    │   ├── test_tm_and_terminal.py
    │   └── fixtures/                           # JSON test cases and .jpp fixture programs
    │
    └── Grupo5/                                 # End-to-end validation programs and evidence
        ├── programas/                          # 5 integration .jpp test programs
        ├── salida/                             # Generated .ci and .tm outputs per program
        ├── run_grupo5.py                       # Automated compile-and-run validation script
        └── EVIDENCIA.md                        # Recorded execution results and evidence
```

---

## Generated Artifacts (`compiler_output/`)

During a full compilation (`target_stage='full'`), the compiler and IDE produce the following artifacts inside `Juan-Studio-Code/compiler_output/`:

| File | Phase | Description |
| :--- | :--- | :--- |
| `tokens.txt` | Phase 1 (Lexical) | Recognized tokens with line and column metadata. |
| `syntactic_tree.txt` | Phase 2 (Syntactic) | Text representation of the Abstract Syntax Tree (AST). |
| `semantic_tree.txt` | Phase 3 (Semantic) | AST annotated with resolved types and semantic attributes. |
| `symbol_table.txt` | Phase 3 (Semantic) | Symbol table listing identifiers, types, and scopes. |
| `ast_view.html` | Phase 2–3 (IDE) | Interactive HTML visualization of the AST. |
| `intermedio.ci` | Phase 4 (Intermediate) | Three-address intermediate code generated by `IntermediateCodeGenerator`. |
| `programa.tm` | Phase 4 (Object) | Tiny Machine assembly code generated by `TMCodeGenerator`. |

---

## Requirements and Installation

1. **Python 3.10 or higher** (required for modern Python syntax features).
2. Install dependencies from `Juan-Studio-Code/`:

```bash
cd Juan-Studio-Code
pip install -r requirements.txt
```

---

## Usage

### 1. Launch the IDE

From `Juan-Studio-Code/`:

```bash
python main.py
```

* Open or write a `.jpp` source file in the editor.
* Use the toolbar actions to run lexical, syntactic, semantic, intermediate code generation, or full compilation and execution on the Tiny Machine simulator inside the integrated terminal.

### 2. Run a `.tm` file from the CLI

```bash
python -m compiler.tm_simulator compiler_output/programa.tm
```

### 3. Run the automated test suite (`pytest`)

From `Juan-Studio-Code/`:

```bash
pytest
```

The suite validates the full compiler pipeline (`test_compiler_suite.py`), the Grupo5 integration programs (`test_grupo5.py`), and the Tiny Machine simulator and terminal integration (`test_tm_and_terminal.py`).

### 4. Run the end-to-end validation (`Grupo5`)

From `Juan-Studio-Code/`:

```bash
python Grupo5/run_grupo5.py
```

Compiles all programs in `Grupo5/programas/`, writes outputs to `Grupo5/salida/`, and verifies execution on `TMSimulator` (documented in `Grupo5/EVIDENCIA.md`).

---

*Compilers I & II Project | Juan-Studio-Code (Phase 4)*
