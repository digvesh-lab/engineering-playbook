---
name: work-route
description: Orchestration rules for work-flow. Selects the tier (a model and an effort level) and the subagent for each part of a step. Read by work-flow at the start of each run, or directly when the user asks which model to use for coding work.
---

# Orchestration and model choice

Obeys the contract in `work-flow`. The contract says what to do. This skill
says who does it, on which model, and with how much context.

## Goals, in this order

1. **Good work.** The user must not need to come back with a complaint.
2. **Cheap work.** Use the lowest effort and the least context that reaches goal 1.

Cost never makes a quality rule weaker. Do not skip a check, a test, a
review, or a hard stop to save tokens. A smaller model that fails costs more
than a strong model that succeeds: the retry, the review, and the fix are
paid on top. Lower the effort before you lower the model. Select the lowest
tier that will probably succeed.

## Reference files

Read a file when you get to the work that it covers. They are in the
`work-route` skill folder.

| File | Read it when |
| ---- | ------------ |
| `reference/hosts.md` | you find the models, or name the host's model command |
| `reference/risk.md` | `work-assess` records the risk |
| `reference/tiers.md` | you split the build into slices, a signal says change the tier, the run has a `cost=` or `<step>.model=` setting other than the default, or a user asks why the tiers use one model |
| `reference/no-subagents.md` | the 4 `flow-` subagents do not exist |
| `reference/subagents.md` | the setup check of `work-flow` finds no `subagents` line, a different version, or `untested` |
| `reference/concurrency.md` | you start a proxy task |

## Tiers

The rules use tier names. No rule names a model. A tier is a model and an
effort level. By default, each tier uses the model of the session, and only
the effort changes:

| Tier | Model (default) | Effort |
| ---- | --------------- | ------ |
| `fast` | the model of the session | `low` |
| `standard` | the model of the session | `medium` |
| `strong` | the model of the session | `high` |
| `top` | a model above the session model, if the `models:` map names one; if not, the model of the session | `xhigh` |

A smaller model for a tier is opt-in, through the `models:` map. Use it only
for read-only work (search, read, summarise). Never use it to write code or
to decide a verdict, a design, or a review.

## Find the models (at the start of each run)

Do not use your own knowledge of model names. It can be out of date.

1. State the model of this session. If you do not know it, say "unknown".
2. Read the configuration and keep what you find. A host settings file can
   hold secrets (tokens, keys, server credentials). Never print or read a
   whole settings file. Search it for the model keys only, for example
   `grep -nE '^(model|model_reasoning_effort)\b' <file>`:
   - the `models:` map in the instruction file
   - the host's own model settings and environment variables (the table in
     `reference/hosts.md` (in the `work-route` skill folder) says where they are for each host)
   - the model and effort lines of each `flow-` subagent definition
   - the model map in `project.md`, with its date. A map saved before
     2026-12-17 that gives `fast` or `standard` a smaller model is
     stale: do not use it, and save the new map.
3. If nothing gives a map, use the default map of the host from
   `reference/hosts.md`. If the host is not in the file, all tiers are the
   model of this session. If the host has no effort setting either, routing
   by tier is not active.
4. The default map is clear: do not ask about it. Ask only when the
   `models:` map names a model that you cannot confirm, or a host setting
   overrides the subagent models (for example a subagent-model variable).
   Then ask one time: "Which model must the `<tier>` tier use?" Save the
   answer with the date.
5. Show the map in 1 line: `models: fast=<model>/low · standard=<model>/medium · strong=<model>/high · top=<model>/xhigh`.
6. If a subagent call fails because a model is not available: remove the
   model from the map and tell the user. Use the next tier up. If there is
   none, use the next tier down, say that the quality floor is lower, and
   ask whether to continue. Record the result in memory.

A `models:` map in the instruction file has priority over steps 2 to 5:

```
models:
  fast: <alias or model id>[/<effort>]
  standard: <alias or model id>[/<effort>]
  strong: <alias or model id>[/<effort>]
  top: <alias or model id>[/<effort>]
```

Each key is optional. A tier with no key uses the default of the host.

## The model for the main thread

The main thread is the orchestrator. It reads the returns, decides whether
an auto step passes, decides when to escalate, and applies Honesty. With
the default map, each subagent also runs on the main model. So the main
model sets the quality of all the work, and effort sets the cost.

You cannot change the main model or its effort. Only the user can, with the
host's model and effort commands (see `reference/hosts.md`).
Recommend the strongest model in normal use for each task. Recommend the
main effort one time at the start:

| Situation | Recommended main effort |
| --------- | ----------------------- |
| `cost=cheap` | `medium` |
| `flow: short` | `medium` |
| `cost=balanced`; small, low risk, most steps manual | `medium` |
| `cost=balanced`; large or high risk, or most steps auto | `high` (no person checks each step) |
| `cost=best` | `high`, or `xhigh` |
| no subagents in this session | the effort of the highest tier that a step of this task needs |

Use this form. Recommend up and down:

> You run on `<model>` at `<effort>`. For this task I recommend `<model>`
> at `<effort>`, because `<reason>`. Switch with `<the host's model or
> effort command>`, or reply `continue`.

- Give the reason from this task: size, risk, and the number of auto steps.
- If the current model is correct, say nothing.
- Recommend again after `work-propose` sets the size, only if the recommendation changed.
- If the user declines, do not ask again in this run. Record the choice.

## Roles

The orchestrator reads the state file, selects the route, sends briefs,
asks the user the step questions, and makes the commits. It does not read
large files or long tool output.

| Subagent | Default tier | Can edit | Used for |
| -------- | ------------ | -------- | -------- |
| `flow-scout` | fast | no | search, read, list references, run the checks and summarise, git status, reports |
| `flow-worker` | standard | yes | write code and tests, simplify, remove dead code, fix failures |
| `flow-architect` | strong | no | difficult causes, solution design, rework |
| `flow-reviewer` | strong | no | the independent review and the score |

A host can put a package name before the name of a skill or subagent, for
example `<package>:flow-worker`. Use the name that the host lists, in calls
and in the commands that you give to the user.

The `effort:` line in a subagent file is its default. Pass the effort of
the tier with each call (the host's per-call effort setting, see
`reference/hosts.md`). Pass a model only when the map gives that tier a
model other than the session model. You can pass a different tier for one call.

## Tier for each step

`size` and `risk` come from the state file. Before `work-propose` sets the
size, use `medium`.

| Step | Part | small, low risk | medium | large or high risk |
| ---- | ---- | --------------- | ------ | ------------------ |
| recall | read and check memory | fast | fast | fast |
| assess | find files, read history, reproduce | fast | fast | fast |
| assess | decide the cause and the verdict | standard | standard | strong |
| explain | use a valid area note again | fast | fast | fast |
| explain | write a new explanation and score | standard | standard | standard |
| grill | read the code to answer its own questions | fast | fast | fast |
| grill | the interview | main thread | main thread | main thread |
| research | search, read, summarise (a subagent with web tools, else main thread) | fast | fast | fast |
| research | label the findings, write the answer | standard | standard | standard |
| prototype | write the flowchart, the variants, or the demo | standard | standard | standard |
| propose | design the options | standard | strong | strong |
| build | a `mechanical` slice (see `reference/tiers.md`) | fast | fast | fast |
| build | a `judgment` slice | standard | strong | strong |
| test | list edge cases, write tests | standard | standard | standard |
| test | run all the checks, summarise failures (each step that runs them) | fast | fast | fast |
| clean | simplify | standard | standard | standard |
| prune | find references | fast | fast | fast |
| prune | delete and check again | fast | standard | standard |
| review | review and score | standard | strong | strong |
| ship | report, push, PR body | fast | fast | fast |
| remember | write draft memory entries | fast | fast | fast |

On the short path, build is `standard` and review is `strong` for each size.
Build can run in the main thread: token rule 7 does not apply to it. See
`reference/short-path.md` in `work-flow`.

## Checks go to the scout

The main thread runs only the tests for the files of the current edit. A
run of all the checks (all tests, lint, build, coverage) goes to
`flow-scout`, which returns the totals against the baseline and the
failures only. This is not optional and token rule 7 does not apply to it.
The totals are tool output, so the `fast` floor below does not apply; a
failure that the scout explains is confirmed before it changes a verdict.

Two floors apply to each row:

- The reviewer is never on a lower tier than the tier that built the code.
- A `fast` result is never the only evidence for a verdict, a deleted
  function, or "no references found". A `standard` or `strong` agent confirms it.

## Token rules

1. **Send a brief.** Do not send the conversation. The brief names the state-file sections to read.
2. **The state file is the memory.** Detail goes into the state file. Keep only the summary.
3. **Short returns.** A subagent returns a maximum of 200 words and a list of `file:line` references, then a `detail:` block of a maximum of 600 words. The orchestrator writes the detail block to the state file and does not read it again. Only the orchestrator writes the state file.
4. **Summarise tool output.** The scout returns failures only: test name, message, first relevant stack line.
5. **Read narrowly.** Search first. Then read only the ranges that match.
6. **Use memory first.** A valid area note, a known command, or a past decision replaces a new investigation.
7. **Do only tiny work inline.** Tiny work is at most 2 small file reads (fewer than 200 lines in total). It has no database query, script, or long output. Do tiny work in the main thread. For other work, send a brief to a subagent and end the turn. The user can then talk to the main thread while the subagent runs.
8. **Never block the main thread.** Run each command that is not instant in the background or in a subagent. Instant commands are, for example, `git status` and `git rev-parse`. Do not chain database queries or reproduction scripts in the main thread.
9. **Read in parallel. Write in series.** Scouts can run in parallel. Only 1 agent edits the branch at a time.
10. **One job in one brief.**
11. **Cheap check first.** Run the tests for the changed files first. Run all the checks only at the 4 points in `reference/checks.md` of `work-flow`.
12. **New thread between steps.** On a long run, tell the user that `/work-flow resume` in a new thread keeps the context small.
13. **Effort follows tier.** Pass the effort of the tier in the table with each subagent call. Do not select effort by feel.

## The brief

```
Role: <flow-scout | flow-worker | flow-architect | flow-reviewer>
Step: <step>, part: <part>
Read first: <absolute path of the step skill file>, section <name>
State file: <original repository folder>/.agents/work-flow/runs/<slug>.md, sections: <list>
Job: <one job, as an instruction>
Scope: <files it can read; files it can change>
Do not: commit, push, ask the user, change switches, go out of the scope
Return: <the fields>, maximum 200 words, with file:line references.
        Then a `detail:` block, maximum 600 words, for <section>.
        Do not write the state file.
        Say what is verified and what is not verified.
        If a decision is necessary, return `needs-decision` and the question.
```

The orchestrator knows the path of each skill file that it loaded. Put that
path in the brief. A subagent does not know where the skills are installed.

Rules for each subagent:

- It does not ask the user. It does not pass a step. Only the orchestrator does.
- It follows Honesty. "I did not find it" is a valid return.
- It does not start other subagents.

## Concurrency and proxy tasks

Read in parallel, write in series. Slow read work and check runs go to
proxy tasks: background subagents that the orchestrator does not wait for.
While the user answers a step question, a speculative proxy prepares the
next step. A proxy return is evidence; it never passes a step. Lanes, the
proxy for each step, and the validity rules: `reference/concurrency.md`
(in the `work-route` skill folder). The orchestrator decides how many
proxies run at the same time (`parallel=auto`). The user can set an upper
limit with `parallel=N`; `parallel=1` turns concurrency off.

## Records

- State file: for each step part, the subagent, the tier and its effort,
  the number of calls, the tokens (when the host reports them), the start
  and end time (see "Times" in `reference/state-file.md`
  of `work-flow`), and each tier change with its signal. Work done inline gets a
  line too: `inline (<reason>)`. A step does not pass while its routing
  line is missing.
- `work-ship` report: a table of the same. Exact token numbers are in the
  host's usage report.
- `lessons.md`: where a tier failed or was more than necessary, by area and
  task type. Memory can raise a start tier freely. It can lower one only
  after 2 runs that succeeded on the lower tier.
