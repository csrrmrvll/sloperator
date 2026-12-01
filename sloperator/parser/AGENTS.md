# Parser Conventions

Apply these when editing `sloperator/parser/parser.py` or the grammar in `docs/spec.md`.

## Use one method per grammar rule

- Every non-terminal in the spec grammar gets its own `Parser` method named after it
  (`logic_or`, `equality`, `comparison`, `term`, `factor`, `unary`, `call`, `primary`, ...).
- Keep the methods layered by precedence: each rule parses the next-tighter rule and loops over
  its own operators. Do not inline a rule into its caller.
- When adding or changing a rule, update the method chain and `docs/spec.md` together.

## Make syntax errors describe what token was found

- Raise syntax errors through `self.expect(...)` or `self.error(self.peek(), message)` so the
  offending token is included consistently.
- Write the expectation first (`expected ')' after arguments`); `error()` appends either
  `, found '<lexeme>'` or `, but reached end of file`.
- Never hard-code the found token in the message — pass the token so EOF, line numbers, and
  quoting stay consistent.
- Error text is asserted verbatim in `tests/test_errors.py` and `tests/test_cli.py`, so keep the
  existing lowercase, unpunctuated style when changing messages.
