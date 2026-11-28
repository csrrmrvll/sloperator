# Sloperator

A tree-walking interpreter for [SlopLang](docs/spec.md), written in Python.

## Quick Start

```bash
uv run sloperator.py path/to/program.slop
uv run sloperator.py --check path/to/program.slop  # syntax check only
uv run sloperator.py examples/fib.slop
```

## Validation

```bash
uv run pytest               # tests
uv run ruff format --check  # formatting
uv run ruff check           # linting
uv run ty check             # type checking
```

## Language

See [docs/spec.md](docs/spec.md) for the full SlopLang specification, including
the Slop words, values, variables, control flow, functions, and operators.

## Layout

| Path            | What it is                           |
| --------------- | ------------------------------------ |
| `sloperator.py` | Command-line entrypoint              |
| `sloperator/`   | Lexer, parser, evaluator, and runner |
| `docs/spec.md`  | Language specification               |
| `examples/`     | Example programs                     |
| `tests/`        | Pytest suite                         |
| `playground/`   | Web server and editor page           |

## Playground

```bash
uv run playground/server.py
```

Then open <http://localhost:8080>.
