---
name: work-propose
description: Step 5 of work-flow. Proposes 1 to 3 solutions and gets one approved. Use through work-flow after assess, or to rework a solution.
---

# Step 5: propose solutions

Obeys the contract in `work-flow`. Read only: do not edit a file before the
user approves a solution.

## Do

1. Read the decisions and lessons from memory. You can offer a rejected
   option again only if you say that it was rejected, why, and what changed.
2. On a rework: start with what the failed attempt showed. Do not offer the
   same approach with no change.
3. If the problem is common and the code does not show how to solve it,
   call `work-research` for prior art before you design the options.
   Cite each finding that an option uses, with its label.
4. Design each option against the "Requirements" in the state file.
5. Offer 1 to 3 options. On the short path, offer 1. If a second option is a
   real choice, or the size is `large`, change to the full path (see
   `reference/short-path.md` in `work-flow`). Label each:
   - **Aligned**: fits the current design. Uses existing patterns, helpers, and conventions.
   - **Upgrade**: makes the design better. Say what changes, why it is
     better, and the cost of the migration.
6. For each option give:
   - a summary
   - the exact file list, with test files
   - the risks, and what can break in other places (callers, data, public API)
   - the test plan: the proof for the task type, the edge cases, and the test
     seams (where the tests meet the code). Each acceptance criterion needs
     a test. Prefer existing seams, at the highest level, and as few as possible.
     If the project has no test setup, name the check script and the
     real-run steps. Name no test files. See "No test setup" in
     `reference/checks.md` of `work-flow`.
   - the guard for each assumption in "Outside sources" of the state file
     (see "Guards" in `reference/outside-sources.md` of `work-flow`). Put
     each guard in the file list and give it a test. An option with no guard
     for an assumption is not complete.
   - how to undo it after a merge
   - the size, from the behaviour and the contracts that change, not from
     the file count:
     - `small`: 1 behaviour in 1 module; no change to a public contract
       (API, schema, config format, event, file format)
     - `medium`: up to 3 behaviours or 2 modules, or 1 change to a public
       contract; no data migration
     - `large`: more than `medium`, a data migration, a new module or
       pipeline, or more than 1 pull request

     The file count is only a hint. Do not count tests, wiring (module
     registration, DTOs, barrels), or docs.
7. Call `work-prototype` if the options differ in one of these:
   - the screens, the layout, or the user flow
   - a state model that is hard to judge on paper

   Use the variant that the user chose in the recommendation.
8. Measure each data rule. A rule that classifies, matches, merges, or
   skips records must be run against the data before it is an option or an
   acceptance criterion. Rules on names, identifiers, dates, and time zones
   are data rules. Give the count of records it hits and the cases
   that break it. If the data cannot be read in this step, label the rule
   `unverified` and make the measurement the first build task.
9. Recommend one option. Give the reason. The recommendation is the option
   that is best for the code. It is not the smallest option or the option
   that the user named first.
10. For a `large` option, say whether it can be split. If
   `borrowed/to-tickets.md` exists in the `work-flow` folder, use its method
   for the split. Write the pieces and what blocks what to the state file.
   Say whether `delivery: single` or `delivery: stacked` fits better (see
   `reference/tickets.md` in `work-flow`). Publish nothing in this part.
11. Write all the options to the state file.
12. Write the plan in plain words for the recommended option (see "Plan in
    plain words").

## Plan in plain words

The user must understand the plan without reading code. Write it for the
recommended option, in at most 12 lines:

- **Now**: what is wrong or missing, in 1 or 2 sentences.
- **Change**: what we change, and what the user or the client sees after it.
- **Risk**: what can go wrong, and how the plan stops it. Name each
  assumption about an outside source in plain words, and what shows that it is wrong.
- **How we will know it works**: 1 line for each test-plan item and each
  acceptance criterion. Use the form "When <situation>, <result>."
  Say if a line is checked by hand and not by a test.

Use the voice and the Honesty rules of
`work-standup/reference/plain-language.md`. If that file is not there,
use everyday words, short sentences, and no file, function, or tool names.
Write it to "Plan in plain words" in the state file. Show it before the
options, on manual and on auto. `work-test` marks each "How we will know
it works" line.

## End of step

Ask: "Which option? You can also change one, combine them, or suggest your own."

If the user suggests an approach, or selects an option that you did not
recommend: check it against the code. Follow Honesty in `work-flow`. If it
is as good or better, say so and use it. If it is weaker, give the evidence
and the cost, and ask one time. Do not agree first and find the problems
later. Wait for a clear decision.

Switch: `propose`.

- `propose:auto`: pass only if:
  - `risk` in the state file is `low`
  - the recommended option is Aligned
  - it adds no dependency and does not change a public API, a schema, or a
    config format, unless the task asks for that
  - it is in the size limit of the switch (default `size<=medium`)
  - it was not rejected in an earlier run
  - it is not split with `delivery: stacked`
  - each assumption in "Outside sources" has a guard and a test
- `propose:auto(upgrade)`: pass also for a recommended Upgrade option. Only
  the user sets this. Without it, auto asks about each Upgrade option.

On auto, tell the user in 1 line which option you took and why.

## Output

Record in the state file: the approved solution, its file list, its test
plan, and its `size`.

- The file list is the scope for build, test, clean, and prune (see Scope in `work-flow`).
- `work-route` uses the size and the risk to set the model tiers.
- If the approved option changes the design, or you rejected an option for a
  reason that will stay important, write a decision record (see
  `work-memory`).

## Tickets

Do this after a solution is approved. Read `reference/tickets.md` in the
`work-flow` skill folder and follow it.

Ask: "Create a GitHub issue for this work?"

Switch: `tickets`. On auto, pass only if each auto condition in
`reference/tickets.md` is met. `tickets:skip` creates no issue.

If the approved solution is split into pieces, follow "A split and the
scope" in `reference/tickets.md`. With `delivery: single`, this run builds
only the first piece that nothing blocks. With `delivery: stacked`, it
builds each piece in order. The file list of the current piece is the scope.

## Next

`work-build`
