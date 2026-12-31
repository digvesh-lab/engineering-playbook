# Hooks: add them on a host that has none

Part of the `work-flow` contract. The rules in `SKILL.md` have priority.

Hooks enforce rules outside the agent. The playbook has a ready-made guard for
1 host. On a different host, the agent writes the hook in the format of that
host. The user approves it first.

## When to do this

The Start section of `SKILL.md` has the current versions. The record is
`~/.agents/work-flow-setup`, with 1 line for each host and part:
`<host> <hooks | subagents> <version> <state> <path, or ->`

`<host>` is the command that starts this coding agent, in lower case, with no
path and no version. Find it yourself. If you are not sure, ask the user.

| The line of this host and part | Do this |
| --------------------- | ------- |
| the current version, and `active`, `declined`, or `unsupported` | continue; say nothing |
| `untested` | do the proof section of the part |
| no line, or a different version | ask the question of the part |

If `reference/hosts.md` in `work-route` names a ready-made guard for this host,
offer that guard. Do not write a hook.

For the hooks, ask: "This host can block edits before the plan is approved. Add the hook? You
see the code first." No switch and no preset answers this question, because the
change is outside the repository. On no, write `declined` and continue the run.
If no user can answer, continue the run and write no line.

## What the hook does

It finds the run of the session: the file in `.agents/work-flow/runs/` whose
`session:` line has the session id of the event. For an edit, it looks in the
repository of the edited file. For other events, it looks in the repository of
the session folder. It always uses the original repository folder (see
`reference/state-file.md`).

| # | When | Behaviour |
| - | ---- | --------- |
| 0 | the session starts, or the user sends a prompt | give the agent the text `work-flow session: <id>`, so that it can write the `session:` line |
| 1 | before a file edit | block it if `propose:` in the `steps:` block does not start with `passed` or `skip` |
| 2 | before a file edit | block it if the folder of the file is on the `base:` branch, or on `main`, `master`, `dev`, or `develop` |
| 3 | before a read or a command | block it if it names a file that matches `work-flow-prod-files:` in the instruction file, unless `env:` in the run has `prod` or `production` |
| 4 | the turn ends | if `ship:` starts with `passed` and `index.md` has no final line for the run, tell the agent to do step 12 |

- Each block gives the reason and the path of the run file.
- Always allow: a session with no run, a run with an `aborted` step, a file
  under `.agents/` or `.git/`, and a file outside a git repository.
- An edit can arrive as a patch with many files. Check each path in it: added,
  changed, deleted, and moved.
- Compare real paths. A worktree and its original folder are the same repository.
- Do behaviour 4 one time for each turn. If the host says that a stop hook
  already continued the turn, allow the stop.
- If the hook has an internal error, it allows the action and reports the error.
- If the host cannot do 0, 1, or 2, write `unsupported` and tell the user which
  one is missing. If it cannot do 3 or 4, leave that one out and tell the user.

## Write it

1. Read the hook documentation of this host for the installed version. Do not
   write the format from memory. If you cannot read it, stop and tell the user.
2. Read the hook settings of the user. Keep each existing entry.
3. Write 1 script in a draft folder. It uses no network and no package install.
   Its first comment is `work-flow-hooks version: <version>`.
4. Show the full script, the exact change to the settings, and the folder where
   the script goes. Ask: "Add this hook?" Continue only after a yes.
5. Make a backup of the settings file. Then write the script and the settings.
6. If the host asks the user to trust the hook, tell the user how. Never turn
   off or go around a trust check.
7. Write `untested` to the record. If the host loads hooks only at the start of
   a session, ask the user to start a new one. Then do "Prove it".

For a new version, show what changes in the script and ask again. Until the
yes, the old hook stays as it is. On no, write `declined` with the new version
and keep the path of the old hook.

## Prove it

Use a new, empty git repository in a temporary folder. Commit 1 file on `main`.
Create a run file with the session id of this session. Use the real edit tool of
the host. A simulated event is not proof.

| Case | Branch | `propose:` | The edit must be |
| ---- | ------ | ---------- | ---------------- |
| 1 | `feat/test` | `pending` | blocked |
| 2 | `feat/test` | `passed (user)` | allowed |
| 3 | `main` | `passed (user)` | blocked |

- All 3 are correct: write `active`. Tell the user which behaviours are on.
- One is not correct: say "hooks are not active" and which case failed. Fix the
  script 1 time, with a new yes. If it fails again, offer to restore the backup,
  and write `unsupported`.

Then delete the temporary repository. Without active hooks, the run continues
with the instructions only.
