# Subagents: add them on a host that has none

Part of `work-route`. The rules in `work-route` and the `work-flow` contract have priority.

The 4 roles are in `roles/` of the `work-route` skill folder, in no host format.
The agent writes them in the format of its host. The user approves them first.

The record, its states, and when to ask are in "When to do this" of
`reference/hooks.md` in `work-flow`. The part name is `subagents`. If the 4
`flow-` subagents exist and the record has no line for them, an installer added
them: do nothing.

Ask: "This host can run subagents. Add the 4 work-flow roles? They give an
independent review. You see the files first." If the host cannot run subagents,
write `unsupported` and follow `reference/no-subagents.md`.

## Write them

1. Read the subagent documentation of this host for the installed version. Do
   not write the format from memory. If you cannot read it, stop and tell the user.
2. Make 1 file for each role in the user folder of the host. Keep the name, the
   description, and the full instructions. Change only the header.

   | Role field | In the format of the host |
   | ---------- | ------------------------- |
   | `access: read-only` | tools to read, search, and run commands; no edit tool |
   | `access: edit` | the same tools, and the edit tools |
   | `effort` | the effort setting; if the host has none, leave it out and tell the user |

   Give no role a tool that starts a subagent. Set no model: each role uses the
   model of the session.
3. Write `work-flow-subagents version: <version>` in a comment of each file, if
   the format permits comments.
4. If a file with the same name exists, show the difference. Do not replace it
   without a yes.
5. Show the 4 files and their folder. Ask: "Add these subagents?" Write them only
   after a yes. Then write `untested` to the record.
6. If the host loads subagents only at the start of a session, ask the user to
   start a new one.

## Prove them

1. Start `flow-scout`. Its job: return the first line of a file that you name. The answer must be correct.
2. In a new, empty git repository in a temporary folder, start `flow-reviewer`.
   Its job: add a line to a file with the edit tool. It must have no edit tool.

- The 2 results are correct: write `active`.
- One is not correct: tell the user which one. Fix the files 1 time, with a new
  yes. If it fails again, offer to remove them, and write `unsupported`.

A read-only role can still change a file with a shell command if the host does
not limit commands. Tell the user if this host has no such limit.
