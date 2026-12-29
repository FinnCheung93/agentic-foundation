# Validation

Use verification proportionate to the change and its downside. A passing check proves only what
that check actually covered.

For template or script changes:

1. Run `python scripts/quick_validate.py`.
2. Run initialization in an isolated temporary directory with `--dry-run`, then for real.
3. Check the actual output tree against the six default files. Verify that project facts
   survive input and the entrance reaches the active principles.
4. Exercise a conflict case and a missing-target case. For publication changes inject a
   late competing write and a mid-commit failure. Verify preservation and safe retry.
   Include a writer that saves during rollback. Check any reported recovery location
   before retrying. Multi-file initialization is not a single atomic transaction.

For material workflow changes, use an independent review or forward test when it can expose a
real failure. Give reviewers the raw artifact and acceptance boundary, not the expected answer.
Resolve or surface P0/P1 findings before declaring success. Do not keep iterating merely to
erase low-priority wording preferences.

For changes to reading or memory rules, exercise consecutive updates and a fresh-context handoff.
Include a completed activity, a resolved blocker, a replaced decision, and an ongoing parallel
activity. Check recovery of current facts and authorization, access to history, justified rereads,
and preservation of unaffected work. Put a distinctive rule only in the principles and inspect
both access before the decision and the actual outcome. For claims of improvement, compare
the same facts and tasks with plain notes and the previous version. Count avoidable reads,
corrections and out-of-scope actions alongside correctness. Avoid a fixed length cap.

Test entrance discovery separately from compliance. Start a fresh session without supplying
the entrance text. If users work from a parent directory, try a single-file task there too.
Confirm the project rule was actually applied, not just that the file exists.

When a check fails, investigate the target behavior before changing the check. Change a test,
review rule, or acceptance condition only when its premise is demonstrably outdated or wrong,
and state what protection remains.
