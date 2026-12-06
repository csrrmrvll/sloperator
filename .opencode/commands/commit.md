---
description: Review the diff, commit all project changes with the given message, then rebase onto origin/main
---

# Commit

1. **Review the diff.** Run `git status --short` and `git diff` (including staged changes with
   `git diff --cached`) to understand what will be committed. Do not commit generated artifacts,
   secrets, or unrelated changes; stop and ask if anything looks unintended.
2. **Stage and commit.** Stage the project changes with `git add -A` and commit using the message
   from `$ARGUMENTS`:

   ```bash
   git commit -m "$ARGUMENTS"
   ```

   If there is nothing to commit, say so and skip to the rebase step.
3. **Rebase onto main.** Run:

   ```bash
   git pull --rebase origin main
   ```

Report the commit hash and message, then whether the rebase succeeded or hit conflicts. Report
failures before proposing fixes.
