# AGENTS.md

Sloperator is a Python 3.13+ tree-walking interpreter for SlopLang. `docs/spec.md` is the
normative language spec; `README.md` is the user-facing quick start.

## Commands

Run from the project root with `uv`:

```bash
uv run pytest                              # full suite
uv run pytest tests/test_lexer.py::test_name
uv run pytest -k pattern
uv run ruff format                         # rewrite; add --check to verify
uv run ruff check
uv run ty check
uv run sloperator.py examples/fib.slop
uv run sloperator.py --check file.slop     # syntax only; flag may follow the path
uv run playground/server.py [port]         # default 8080
```

Before finishing, run `pytest`, `ruff format --check`, `ruff check`, and `ty check`. The
`validate` skill runs the first three; the README also requires `ty check`. There is no CI,
so these local checks are the source of truth.

## Execution flow

`sloperator.py` -> `sloperator/runner.py` (`run_program`, `check_source`; `run_source` is the
in-process helper used by tests) -> `lexer.tokenize` -> `parser.parse` ->
`evaluator.Interpreter.run`.

Subpackages: `lexer/` (scanner, tokens), `parser/` (parser, frozen-dataclass AST),
`evaluator/` (interpreter, environments, values).

- All language errors are `SlopError` subclasses in `sloperator/errors.py`. The CLI exits `1`
  and must never print a Python traceback; tests assert diagnostic text verbatim.
- `examples/*.slop` are auto-discovered by `tests/test_examples.py`. Every example must exit
  `0`, write nothing to stderr, and print non-empty stdout.

## Language and interpreter gotchas

- Source is Unicode: `“ ”` strings, `—` comments, `✨` terminator, `✅`/`❌` booleans. Each
  emoji accepts an optional U+FE0F. A syntax change touches scanner, parser, AST, interpreter,
  tests, and `docs/spec.md`.
- Only the 7 words in `KEYWORDS` are reserved; there is no `for`, `break`, `continue`, or
  `else if`. String escapes are only `\n`, `\t`, `\”`, `\\`.
- The interpreter dispatches AST nodes with `match` and raises `NotImplementedError` for
  unknown nodes. Add arms to both `execute` and `evaluate` when extending the AST.
- `bool` subclasses `int`: use `evaluator.interpreter.is_number()` (or `type(x) is int`) for
  number checks. Equality deliberately requires identical types, so `✅ == 1` is false.
- `/` truncates toward zero; division by zero is a runtime error. Calls are capped at 500
  (`MAX_CALL_DEPTH`), and Python `RecursionError` is converted to "stack overflow";
  `runner.py` raises the Python recursion limit to 20,000.
- Every `{...}` creates a new `Environment`. `ralph` uses a fresh environment each iteration;
  functions resolve names through `self.globals`, so there are no closures.
- `ship` unwinds via the `ShipSignal` exception. The parser rejects `ship` outside a
  `clanker` and nested `clanker` declarations.
- Verified spec/code divergences (add regression tests if touched): `ralph` executes its body
  once before the first condition check (`evaluator/interpreter.py`), and the parser makes
  `==`/`!=` bind tighter than `<`/`<=`/`>`/`>=` (`parser/parser.py`), contrary to
  `docs/spec.md`.

## Tests

- `tests/test_evaluator.py` has `run()` and `fails()` helpers for end-to-end snippets; use
  them for semantics. `test_lexer.py` / `test_parser.py` cover tokens and grammar,
  `test_errors.py` covers diagnostics, and `test_cli.py` spawns the real CLI with
  `sys.executable` (not `uv`).
- Follow the existing `@pytest.mark.parametrize` style for expression cases.

## Repo notes

- `uv.lock` is committed but excluded from ripgrep via `.ignore`.
- The playground writes `logs/runs.log` (gitignored and ignored by the file watcher); its
  `POST /run` request has a 5-second timeout.
- `opencode.jsonc` asks before shell commands but pre-approves `run_slop`, so prefer that tool
  for `.slop` files. It denies reading `.env`.
- `.opencode/agents/review.md` is a read-only review agent; `.agents/skills/validate/SKILL.md`
  is the validate skill.
- Commit messages use Conventional Commits (`feat:`, `fix:`, `test:`, `chore:`, `docs:`).
