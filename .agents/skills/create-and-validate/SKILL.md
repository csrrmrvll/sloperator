---
name: create-and-validate
description: Create a SlopLang example and exact-output test, then run the full validation checklist
---

# Create And Validate

Use this when asked to cover a SlopLang language feature end to end: add an example program with
an exact-output test, then verify the project.

This skill is a sequence of two existing skills. Do not restate their steps here; load them.

## Workflow

1. **Create the test program.** Load the `create-test-program` skill and follow it to add the
   example and its exact-output regression test.
2. **Validate.** Load the `validate` skill and follow it to run the full checklist.

## Notes

- Run the checks from the `validate` skill after the example and test are in place, including any
  formatting the new files need.
- Report failures before proposing fixes.
