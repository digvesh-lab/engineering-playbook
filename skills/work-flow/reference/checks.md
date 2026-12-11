# The checks: detail

Part of the `work-flow` contract. The rules in `SKILL.md` have priority.

- **Commands.** Use the `checks:` block in the instruction file. If there is none, use
  project memory. If there is none, find the commands (package scripts,
  Makefile, CI config), confirm them with the user one time, and save them
  to memory.
- **Baseline.** Run the checks on the new branch before any change. Record
  each failure as pre-existing. "The checks pass" means: no failure that is
  not in the baseline. Do not fix or hide a baseline failure. List it under
  "Open items". The baseline can start early, as a speculative proxy on the
  commit that the branch will start from (see `reference/concurrency.md`
  in `work-route`). It is the baseline only if the branch starts from that commit.
- **Flaky tests.** If a test fails and then passes on a second run, record
  it as flaky. Run it 2 more times. A flaky test is not proof.
- **Order.** Run the tests for the changed files first.
- **When to run all the checks.** At these 4 points of a round:
  1. the baseline, before any change
  2. before the `work-build` commit
  3. in `work-test` (item 4)
  4. after `work-prune`, before `work-review`, if clean or prune changed a file

  Before their commits, `work-clean` and `work-prune` run the tests of the
  changed files and of their callers, and the full lint and type-check.
  Lint and type-check are cheap and find breaks outside the callers. If
  check 4 fails, start the fix loop in the phase that made the failure.
  The first attempt is to undo its last change. Each review round runs
  checks 2 to 4 again.
- **No test setup.** The project has no test setup when it has no test
  runner (package scripts, Makefile, CI config, a test dependency) and no
  test files. A project that has tests, but none for this area, is not this
  case: add the tests. With no test setup:
  - Do not add a test framework, a test dependency, or test files. That is
    a project decision outside the scope.
  - The proof is a check script or exact steps in the run folder
    (`.agents/work-flow/runs/<slug>/`), never committed, plus the real run.
    A bug proof must still fail before the fix and pass after it.
  - Lint, type-check, and build are still the checks, if they exist.
  - In the test plan, say the cost: no test stays in the repository, so a
    later change can break this one with no warning.
  - Recommend a test setup one time for each repository. Ask: "This project
    has no tests. Do you want an enhancement issue to add a test setup?"
    This question is never auto. On yes, create it with the rules in
    `reference/tickets.md`. Record `tests: none` and the answer in
    `project.md` (see `work-memory`). Do not ask again unless the user asks.
- **No weaker checks.** Do not delete, skip, or loosen a test. Do not edit a
  snapshot or a lint rule to agree with new output. The only exception is
  an approved solution that says so.
