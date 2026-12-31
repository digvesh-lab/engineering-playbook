# Rejected work: detail

Part of `work-memory`. The rules in its `SKILL.md` and the `work-flow`
contract have priority.

Memory holds accepted work only. A rejected run leaves 1 line, so that a
later run does not propose the same work again.

**Before a PR** (the user aborts, or rejects the work):

1. Replace the `in-progress` line of the run in `index.md`:
   `<date> <slug> | <type> | rejected: <task>, <reason>`. Use the user's
   reason. If there is none, ask one time. If the user gives none, write `no reason given`.
2. Write no lesson, decision, area note, or other note from the run.
3. Mark the current step `aborted (user)` in the state file.
4. Keep the state file for now. The recall step of the next run deletes it.
5. Delete no code, branch, or worktree. Say what exists.

**After a PR** (you or the user closes it without a merge):

1. Replace the line of the run with `<date> <slug> | <type> | rejected: <task>, <reason> | <PR>`.
2. Remove or correct the notes from this run that describe code that did not ship.
3. Keep a lesson that is true without that code.
4. Keep the state file.

A run with no change for 24 hours and no PR is `abandoned`, not `rejected`.
The user did not decide. Keep its state file.
