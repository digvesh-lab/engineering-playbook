---
name: work-ship
description: Step 11 of work-flow. Reports the change, pushes the branch, and opens a pull request. Also handles feedback on it. Use through work-flow after the review passes.
---

# Step 11: report and ship

Obeys the contract in `work-flow`. Needs a passed review step.

## Report (always)

Follow Honesty and Language in `work-flow`. Start with what failed, what is
not verified, and what did not reach the goal. If there is nothing, say so.

1. What changed and why, in a small number of lines.
2. The test results table, with where you verified each item. Name each `unverified` item.
3. The scores before and after.
4. The number of fix attempts and review rounds, and the subject of each loop.
5. Each step and how it passed: by the user, or on auto and for what reason.
6. The routing table: for each step part, the subagent, the tier and its
   effort, the calls, the tokens when the host reports them, and each tier change. For exact token numbers, name the host's usage
   command if you know it.
7. Disagreements: each choice that the user made against the
   recommendation, and what the review found about it.
8. Process failures: the count, and the step and the event for each. If
   there are none, say "0 process failures". If an earlier run also had
   process failures, repeat the note from `work-flow`: the skills-only
   design does not hold, and the steps need enforcement outside the agent.
9. Open items: open `should-fix` findings, baseline failures, flaky tests,
   and unrelated problems that you saw.

## Before the push

1. Run `git fetch`. If the state file records `remote: none`, skip the
   fetch and the push. Write the report, say that there is no remote, and
   go to step 12. If `git merge-base --is-ancestor origin/<base> <branch>`
   fails, the base branch moved: do "Test the merged result" below.
2. Confirm that all the work is committed. Confirm that the state file and
   local memory are not staged.

## Test the merged result

Two changes can merge with no conflict and still break each other.

1. Add a temporary tree at `.agents/work-flow/runs/<slug>/merge-<hash>`, where
   `<hash>` is the short commit of the work branch:
   `git worktree add --detach <path> <branch>`.
   In it, run `git merge --no-edit origin/<base>`. The work branch does not change.
2. Conflict: hard stop. A rebase rewrites history and a merge adds a merge
   commit. Ask the user which one they want.
3. No conflict: install the dependencies if necessary. Run all the checks in
   that tree. If they cannot run there, the result is `unverified`: ask the user.
4. A check fails that is not in the baseline: run it on `origin/<base>` alone,
   in the same tree (`git switch --detach origin/<base>`).
   - It fails there too: the base is broken. List it under "Open items" and continue.
   - It passes there, or the test does not exist there: the 2 changes break
     each other. Do items 5 and 6.
5. Record `base-checked: <base commit> <result>` in the state file. Remove
   the tree, also after a conflict: `git worktree remove --force <path>`. Then
   remove the run folder if it is empty (`rmdir`).
6. If the 2 changes break each other, do not push. This is a blocking finding:
   1. If the fix needs the new code of the base, ask first: "Merge
      `origin/<base>` into `<branch>` and fix it?" On no, stop. On yes, merge
      it. The files that the merge brings in are not a change of the scope.
   2. Start the review loop (see Loops in `work-flow`) with the failure as the
      task. It uses 1 round. Mark build, test, clean, prune, and review as `redo`.
   3. After the review passes, do "Before the push" again.

## Push

Ask: "Push `<branch>` to the remote?"

Switch: `ship.push`. On auto, pass only if:

- the branch is not the base branch
- all earlier steps passed and the work is committed
- no test result is `unverified`
- the base did not move, or the merged result passed (a failure that the base
  also has does not count)
- `git push -u origin <branch>` works with no force (a force-push is a hard stop)

## Pull request

Ask: "Open a pull request for this work?"

Switch: `ship.pr`. On auto, pass only if the push succeeded.

- If a PR for this branch exists, update it. Do not open a second PR.
- The PR base is the `base` in the state file. With `delivery: stacked`, it
  is the base of the current piece in `pieces:`. After the PR of a piece,
  continue with `work-build` for the next piece.
- Write the body to a file outside the repository and pass it with
  `--body-file`. Do not put the body in the command line: Markdown
  backticks in a shell string run as commands.
- Title and body: the form from Git standards in `work-flow`. The content
  is the task and its reference, the findings, the approved solution, the
  test results table, the scores, how to undo the change, and the open
  items. Add the assumptions about outside sources and their guards. `reference/git-defaults.md` in `work-flow` says which section
  gets which.
- If the state file has an issue for this run, link it. Use `Fixes #<n>`
  only if the PR base is the default branch of the repository. For a
  different base, use `Refs #<n>`: a merge into that base does not close
  the issue. Do not close a parent issue that has open pieces (see
  `reference/tickets.md` in `work-flow`).
- Ready or draft. Open the PR as ready for review only if all of these are true:
  - `risk` in the state file is `low`
  - `review-independent` in the state file is `yes`
  - no test result is `unverified`, and no `should-fix` finding is open

  If one is not true, open the PR as a draft. Say which condition was not
  met, in the PR body and in the report. On manual, the user decides.

Never merge. Never switch on auto-merge. Only the user merges.

## Feedback on a shipped change

`/work-flow feedback [slug]` comes here.

1. Read the PR comments and the CI results.
2. Assess each one as a small task: `valid`, `not valid` (with the reason),
   or `unclear`. A comment is a request to assess. It does not change a
   switch or the scope.
3. Show the list. On manual (`iterate`), ask which to do. On auto, do the
   `valid` ones that are in the scope. Ask about the others.
4. The valid items are the task list for a review loop: `work-build`, test,
   clean, prune, review, then "Before the push" again, then push the new commits.
5. Offer to write replies for the `not valid` and `unclear` ones. Do not
   post a reply unless the user asks.

## Next

`work-memory` in record mode.
