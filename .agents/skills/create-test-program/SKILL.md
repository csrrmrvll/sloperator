---
name: create-test-program
description: Add a runnable SlopLang example and an exact-output test for a language feature
---

# Create Test Program

Use this when asked to cover a SlopLang language feature with an example program and an
exact-output regression test. The feature to cover comes from the user's request (for example,
"string concatenation" or "while loops").

## Workflow

1. **Read the spec.** Open `docs/spec.md` and find the section that defines the feature. Treat it
   as the source of truth for syntax, semantics, and output. If the feature is not specified, stop
   and report the gap instead of guessing.
2. **Write the example.** Create `examples/<feature>.slop`, using a short, descriptive snake_case
   name that does not collide with an existing example. The program should:
   - demonstrate the feature directly and unambiguously,
   - stay small and readable,
   - be deterministic,
   - exit `0`, write nothing to stderr, and print non-empty stdout, because
     `tests/test_examples.py` requires every example to run cleanly.
3. **Add an exact-output test.** Add a test to `tests/test_example_outputs.py`, creating the file
   if it does not exist. Follow the existing style when the file is already present. Run the
   example through `sloperator.runner.run_source` and assert the complete stdout exactly:

   ```python
   from pathlib import Path

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


   def test_<feature>_example_output():
       source = (EXAMPLES / "<feature>.slop").read_text(encoding="utf-8")
       result = run_source(source)

       assert result.exit_code == 0
       assert result.stderr == ""
       assert result.stdout == "expected\noutput\n"
   ```

   Derive the expected output from the spec, then confirm it by running the example. Include
   trailing newlines exactly. Use one test function per example.
4. **Run checks.** Run `uv run pytest tests/test_example_outputs.py`, then run the full
   validation checklist from the `validate` skill. Report failures before proposing fixes.

## Notes

- `tests/test_examples.py` already smoke-tests every `examples/*.slop` file; the exact-output test
  is the additional regression check for the specific feature.
- Do not change `docs/spec.md` to fit the example. The example and test must match the spec.
