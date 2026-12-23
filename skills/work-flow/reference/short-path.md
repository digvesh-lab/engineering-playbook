# Short path: detail

Part of the `work-flow` contract. The rules in `SKILL.md` have priority.

The short path keeps the steps that find and prove the change. It relies on
1 strong independent review and leaves out 4 steps. It is a trial: the
evidence is one bug fix (see "Why"). `work-retro` can compare the 2 paths,
because the index line of each run records `flow=`.

## When to use it

`flow=auto` (the default) takes the short path only if all of these are true:

- the verdict is `go`, and `risk` is `low`
- the expected size is `small` or `medium` (see the sizes in `work-propose`)
- the type is bug, feature, refactor, tests, or docs
- each acceptance criterion comes from the task or the user, and no open
  question can change the design
- the outside depth is `none`; or it is `light` and each core question has an
  answer from a sample, a document, or `sources.md`

If one is not clearly true, use the full path. `flow=full` always uses the
full path. `flow=short` is the user's choice: if the risk is high or the size
is large, say so one time (see Honesty), then do it. A forced short path
does not remove a hard stop, a missing acceptance criterion, or an auto condition.

## The steps

| Step | On the short path |
| ---- | ----------------- |
| recall, assess | as usual. Assess also writes the "Requirements" and the core answers |
| explain, grill | `skip (short path)` |
| propose | 1 option. Keep the file list, risks, guards, test plan, undo, size, and the plan in plain words |
| build | `medium` effort (see "Effort"). Before the commit, use the "Do" lists of `work-clean` and `work-prune` on the new code |
| test | as usual |
| clean, prune | `skip (short path)` |
| review | 1 reviewer for the 2 axes, on `strong` or higher. At most 2 reviews |
| ship, remember | as usual |

Write each skip at the correct time. The guard hook reports a skip that
comes after an open step.

- `explain` and `grill`: in the edit that passes assess.
- `clean` and `prune`: in the edit that passes test.

## Effort

- Build: `standard` (`medium`). Build in the main thread if the session is
  known to run at `medium`. If it is not, use 1 `flow-worker` on `standard`.
- Review: `flow-reviewer` on `strong` (`high`), for each size and also with
  `cost=cheap`. The reviewer is never on a lower tier than the builder.

## The review

- Give the reviewer what `work-review` says. The reviewer has no baseline
  scores, so it gives the Before scores.
- Ask for the 2 axes (standards, and spec) in 1 return. Ask it also to find
  code that can be simpler and code that is dead.
- Review 1 has blocking findings: mark build, test, clean, prune, and review
  as `redo`. Fix them. Skip clean and prune again when test passes. Send the
  new diff to the same reviewer. This is review 2.
- Review 2 has blocking findings: the budget is used up. This is a hard stop,
  also on `full-auto`. Do not fix and push without a review. Do not start
  review 3. Report the findings and ask the user. `rounds=N` from the user
  changes the limit.

## Change to the full path

Change when the size becomes `large`, the risk becomes `high`, a second option
is a real choice, or a requirement is not clear. This is a "back to":

1. In one edit, set `flow: full (<reason>)`, set explain and grill to
   `pending`, set each later step that passed to `redo`, and set clean and
   prune to `pending`.
2. Tell the user in 1 line. Continue from explain. Keep the commits and the
   rounds that are used.

A file outside the scope stays a hard stop. Ask first.

## Why

A benchmark on 2026-12-23 did 1 bug fix 3 times, each 1 time, with the same
model and with `medium` effort for the build:

| Path | Acceptance checks | Difficult cases | Cost |
| ---- | ----------------- | --------------- | ---- |
| build only | 9 of 9 | 3 of 12 | lowest |
| build and 1 reviewer at `high`, 2 rounds | 9 of 9 | 11 of 12 | about 2 times |
| all 12 steps, 5 rounds | 9 of 9 | 10 of 12 | about 3 times |

The difficult cases came from the 2 reviewers, so they favour the 2 paths
with a review. This is a signal, not proof. It does not validate the other
task types.
