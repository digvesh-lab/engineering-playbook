# Engineering Playbook

How I work on software projects with coding agents: a set of agent skills
for the work itself, for git conventions, and for project docs. The skills name no agent product.
They run on any agent that reads the [Agent Skills](https://agentskills.io)
format.

| Part | What it is | Where |
| ---- | ---------- | ----- |
| work-flow | a chain of skills that takes a coding task from assessment to a pull request | `skills/work-*` |
| git-standards | default conventions for branches, commits, pull requests, and issues | `skills/git-standards` |
| subagents | 4 role definitions that work-flow uses when the agent supports them | `adapters/<agent>/agents/` |
| work-flow guard | Claude Code hooks that enforce the work-flow gates and records; `install.sh --agent claude` adds them to `~/.claude/settings.json` (`--no-hooks` skips, `--uninstall` removes) | `adapters/claude/hooks` |
| exactbee | the Claude Code plugin: all the skills, the subagents, and the guard hooks in one install | `.claude-plugin`, `adapters/claude/plugin` |
| work-flow-progress | a Claude Code mod: a band that shows the progress of the work-flow run of the current session | `adapters/claude/mods/work-flow-progress` |
| project-docs | a minimal `docs/` folder: 5 items, for agents and people | `skills/project-docs` |
| skill-standards | the rules and a check script for writing a skill in this playbook | `skills/skill-standards` |

## Install

**Claude Code: the exactbee plugin.** One install gives the skills, the
subagents, and the guard hooks. The hooks need `python3`.

```bash
claude plugin marketplace add digvesh-lab/engineering-playbook
claude plugin install exactbee@exactbee
```

Each name gets the prefix `exactbee:`, for example `/exactbee:work-flow <task>`.
This README writes the names without it. `/exactbee:check` reports problems in
the setup and changes nothing. Do not use the plugin and `install.sh --agent claude`
at the same time: each guard check then runs twice. To change from a linked
install to the plugin, or back, run this in the clone:

```bash
adapters/claude/plugin/switch.sh to-plugin   # or: back
```

End each work-flow session first. The script stops while one is open.

**Update the plugin.** Run this and start Claude Code again:

```bash
claude plugin update exactbee@exactbee
```

For automatic updates, open `/plugin`, go to Marketplaces, select `exactbee`,
and turn on auto-update. If you added the marketplace from a clone, run
`git pull` in the clone and start a new session.

**Skills, on any agent.** Needs Node.js.

```bash
npx skills add digvesh-lab/engineering-playbook -g          # all skills, for the user
npx skills add digvesh-lab/engineering-playbook -g -a codex # one agent
```

This installs the skills only. `/work-flow` offers to add the subagents and the
hook at the first run.

**Skills and subagents, from a clone.** This links the files, so a
`git pull` updates them.

```bash
git clone https://github.com/digvesh-lab/engineering-playbook
cd engineering-playbook
./install.sh --agent claude     # or: codex, kiro, agy
./install.sh --agent claude --uninstall
```

| Agent | Skills go to | Subagents go to |
| ----- | ------------ | --------------- |
| `claude` | `~/.claude/skills/` | `~/.claude/agents/` |
| `codex` | `~/.agents/skills/` | `~/.codex/agents/` |
| `agy` | `~/.agents/skills/` | `~/.gemini/config/agents/` |
| `kiro` | `~/.kiro/skills/` | not installed |

**Hooks and subagents on any other agent.** There is no adapter for each agent.
`/work-flow` offers to write the hook and the 4 subagents in the format of the
agent that you use. It shows you the files, asks for your yes, and tests them.
If a new version changes them, it asks again. Your answers are in
`~/.agents/work-flow-setup`. Detail: `skills/work-flow/reference/hooks.md` and
`skills/work-route/reference/subagents.md`.

Install all the `work-*` skills together. `git-standards` and `project-docs`
work alone. Each step skill reads the
contract and the reference files in `work-flow`.

**Without subagents** the flow runs in one thread. It has no routing by tier
and no independent review. That is acceptable for small, low-risk work. For
medium or large work, or high-risk work, install the subagents or use an
agent that has them. If you do not, the review step asks you to continue in
a new thread, and the pull request opens as a draft.

For Codex and Antigravity (`agy`), the installer copies the subagent files, because
model names can be injected at install time (and Codex does not start a subagent
whose definition is a symlink). Run `install.sh --agent codex` (or `agy`) again
after an update.

Each subagent uses the model of the session (`inherit` on Claude Code). The
tiers change only the effort: `fast` is `low`, `standard` is `medium`,
`strong` is `high`, `top` is `xhigh`. A smaller model writes worse code
and costs more in total (see "Why one model" in
`skills/work-route/reference/tiers.md`). On Codex you can still name a model
at install time:

```bash
./install.sh --agent codex --fast-model <cheap model> --strong-model <strong model>
```

`--fast-model` is optional, for the scout only, which only reads and summarises.
`--strong-model` is for the architect and the reviewer. When a model is
withdrawn, run the command again with the new name.

## work-flow

```
/work-flow <task> [preset] [step:manual|auto ...]
/work-flow resume [slug]      no slug: list the runs and select one
/work-flow feedback [slug]
/work-flow status
/work-retro
/work-env-retro [slug]
/work-standup [since=<date>] [run=<slug>]
```

The task is an issue number or URL, pasted text, or a sentence.

| # | Step | Skill | What it does |
| - | ---- | ----- | ------------ |
| 1 | recall | `work-memory` | reads the notes from earlier runs |
| 2 | assess | `work-assess` | selects the task type, checks that the work is necessary, gives a verdict with evidence |
| 3 | explain | `work-explain` | explains the part of the system and gives the current code a score |
| 4 | grill | `work-grill` | questions the requirements and writes a short spec |
| 5 | propose | `work-propose` | proposes 1 to 3 solutions; creates the GitHub issues |
| 6 | build | `work-build` | creates a branch, records the check baseline, writes the solution |
| 7 | test | `work-test` | proof for the task type, edge cases, regression, a real run |
| 8 | clean | `work-clean` | makes the new code simple with no change of behaviour |
| 9 | prune | `work-prune` | removes dead code and debug output |
| 10 | review | `work-review` | an independent review and a score against the baseline |
| 11 | ship | `work-ship` | the report, the push, the pull request |
| 12 | remember | `work-memory` | records notes for later runs |

`git-standards` holds the default conventions for branches, commits, pull
requests, and issues, with one grammar for all four. It applies only where
a repository has no convention of its own. work-flow uses it for each
branch, commit, pull request, and issue in a run. It also works alone. If it
is not installed, work-flow uses the short form in
`skills/work-flow/reference/git-defaults.md`.

Other work-flow skills: `work-research` (searches outside the repository
for prior art and design inspiration; steps 2 to 5 call it when they need
it, switch `research`), `work-prototype` (a flowchart, HTML UI variants, or a
clickable logic demo of the options; `work-propose` calls it when the options
differ in what the user sees, switch `prototype`), `work-route` (which tier, a model and an effort level, and which subagent does each
part), `work-retro` (finds mistakes of the workflow that repeat),
`work-env-retro` (proposes changes to the environment of the agent after a
session: navigation, checks, instruction files, tools),
`work-standup` (a yesterday, today, and blockers update from git, the run
records, and GitHub when `gh` is available; changes nothing),
`work-borrow-update` (updates the borrowed method files).

The contract is `skills/work-flow/SKILL.md`. Each step skill obeys it.

### The short path

A small or medium task with low risk skips explain, grill, clean, and prune.
It keeps the tests and 1 independent review, with at most 2 reviews.
`work-assess` selects the path. Set `flow=short` or `flow=full` in the
message or in `work-flow-defaults:` to select it yourself. It is a trial. Detail:
`skills/work-flow/reference/short-path.md`.

### Switches and automation

Each step has a switch: `manual` (the step shows its result and waits) or
`auto` (the step continues if its conditions are met). A preset sets all of
them: `default`, `manual`, `guided`, `auto`, `full-auto`.

To run with no questions, put this line in the instruction file of the
project (`AGENTS.md` or `CLAUDE.md`):

```
work-flow-defaults: full-auto
```

Auto removes the question. Auto does not remove the work. These continue to
apply on `full-auto`:

- **Auto conditions.** For example, a solution is taken with no question
  only if the risk is low, it fits the current design, is not large, and
  changes no schema, public API, or dependency.
- **Hard stops.** A write to production, a secret, a destructive data
  change, a force-push, a merge, or a file outside the approved scope always
  stops the run and asks.
- **Ready or draft.** The pull request opens as ready only if the risk is
  low and the review was independent. If not, it opens as a draft and says why.

### Settings in the instruction file

| Key | Sets |
| --- | ---- |
| `work-flow-defaults:` | the preset and switches for each run (also read from the user's instruction file for all projects; the project line has priority) |
| `models:` | optional: a model and effort for a tier (`fast`, `standard`, `strong`, `top`); default: the session model at `low`, `medium`, `high`, `xhigh` |
| `checks:` | the commands for tests, lint, type-check, and build |
| `environments:` | how to get to local, dev, staging, and production logs; `data: disposable` on `local` lets a run reset local data with no question |
| `docs:` | where the glossary and the decision records are |
| `work-memory: shared` | commit the project memory |
| `playbook-repo:` | the repository that gets the issues from `work-retro` |
| `work-flow-prod-files:` | glob patterns of production files (for example `.env.production, .env.production.*`); the guard hooks deny reading them while the run does not permit production. Read from `AGENTS.md`, `CLAUDE.md`, `CLAUDE.local.md`, `.claude/CLAUDE.md`, and the user's `~/.claude/CLAUDE.md`. No line: no check |

### Tickets

With the `tickets` switch, `work-propose` creates GitHub issues with `gh`
after a solution is approved: 1 issue for the work, or a parent issue with 1
issue for each piece when a large solution is split. The pull request has
`Fixes #<n>` (or `Refs #<n>` when its base is not the default branch). A run
builds 1 piece, or, with `delivery: stacked` that the user selects, each
piece in order with 1 pull request for each. Detail: `skills/work-flow/reference/tickets.md`.

### Retro

`/work-retro` reads the records of earlier runs: process failures, failed
attempts, review rounds, disagreements, and routing. A mistake that occurs
in 2 runs or more, or 1 missed hard stop, becomes a candidate with its
evidence and one fix. You accept or reject each candidate. An accepted
candidate becomes an issue, and the fix is a normal `/work-flow` run.

A retro changes nothing itself. A mistake where the agent did not obey an
instruction gets enforcement outside the agent (a hook, a permission rule,
a CI check), not one more instruction.

### Files that a run writes

| Path | Holds | Committed |
| ---- | ----- | --------- |
| `.agents/work-flow/runs/<slug>.md` | the state of 1 run | no |
| `.agents/work-flow/memory/` | notes across runs | only with `work-memory: shared` |

A run writes them in the original repository folder, also when the code
changes are in a git worktree. You can then remove the worktree and keep the
notes. Lessons are saved when the pull request opens. Rejected work leaves 1
line in `memory/index.md`.

### Borrowed methods

Some steps use a method file from
[mattpocock/skills](https://github.com/mattpocock/skills) (MIT licence).
The copies are in `skills/work-flow/borrowed/`, with their source commit in
`LOCK.md`. The contract has priority over a borrowed file.
`/work-borrow-update` updates them and shows each change before it replaces a file.

## Project docs

The `project-docs` skill keeps a repository's docs minimal: 5 items, for
agents and for people.

```
docs/
  README.md        what the system is, how to run it, where things are
  architecture.md  one page: the main parts, the data flow, the external systems
  decisions/       one short file for each decision that is still true
  runbooks.md      deploy, rollback, and incident steps
  glossary.md      each domain term and its one meaning
```

The rule: write down only what the code cannot tell you. Docs say why, how
to operate the system, and what the terms mean. What exists and what calls
what comes from the code.

The docs change only when a decision, a run step, a main part, or a term
changes. A bug fix or a new endpoint needs no docs change.

## Skill standards

`skill-standards` holds the rules for a new or changed skill: the kind, the
frontmatter, the description, the body, the borrowed methods, and the places
that must name the skill. Its check script finds broken rules:

```bash
python3 skills/skill-standards/scripts/check.py skills
```

## Licence and credit

MIT. See `LICENSE`. You can use, change, and share this work. Each copy, or
substantial part of it, must keep the copyright notice and the licence text.

The work-flow contract, the step skills, `work-route`, `work-retro`, the
subagent definitions, `git-standards`, and `project-docs` are the
work of [digvesh-lab](https://github.com/digvesh-lab).

The files in `skills/work-flow/borrowed/` are copies from
[mattpocock/skills](https://github.com/mattpocock/skills), under their own
MIT licence (`skills/work-flow/borrowed/LICENSE-mattpocock.txt`).
