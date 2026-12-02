# AGENTS.md

Sloperator is a Python 3.13+ tree-walking interpreter for SlopLang.

## Project layout

- `sloperator.py` — command-line entrypoint.
- `sloperator/runner.py` — pipeline used by the CLI and in-process tests (`tokenize` -> `parse` -> interpret).
- `sloperator/lexer/` — scanner and tokens.
- `sloperator/parser/` — parser and AST dataclasses. Parser-specific conventions live in `sloperator/parser/AGENTS.md`.
- `sloperator/evaluator/` — interpreter, environments, and runtime values.
- `tests/` — pytest suite.
- `examples/` — runnable `.slop` programs; all are auto-tested.
- `playground/` — local web server and editor page.
- `docs/spec.md` — normative language specification.

## Validation

After any code changes, run the formatter from the project root:

```bash
uv run ruff format
```

Run all four from the project root before finishing:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

Run comparison tests on their own with:

```bash
uv run pytest tests/test_comparisons.py
```

## Regression tests

Add a regression test whenever you:

- fix a bug (the test should fail before the fix),
- change parser, evaluator, or CLI behavior,
- change an error message or diagnostic text (tests assert these verbatim),
- add or change an `examples/*.slop` program (`tests/test_examples.py` requires every example to exit `0`, write nothing to stderr, and print non-empty stdout).

## Language behavior

Use [docs/spec.md](docs/spec.md) as the source of truth for SlopLang syntax, semantics, operator precedence, errors, and non-goals. Update it alongside any language change.
