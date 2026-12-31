# Hosts: where each coding agent keeps its settings

Part of `work-route`. The rules in `work-route` and the `work-flow`
contract have priority. Product details change. If a line here conflicts
with what you see in the session, use what you see and tell the user.

| Host | Instruction file | Skills folder (user) | Subagent definitions | Model for each subagent | Effort for each subagent |
| ---- | ---------------- | -------------------- | -------------------- | ----------------------- | ------------------------ |
| Claude Code | `CLAUDE.md`; `AGENTS.md` only if there is no `CLAUDE.md` | `~/.claude/skills/` | `~/.claude/agents/<name>.md` | yes: `model:` in the definition | yes: `effort:` in the definition, and `effort` on each subagent call |
| Codex | `AGENTS.md` | `~/.agents/skills/` | `~/.codex/agents/<name>.toml` | yes: `model` in the definition | yes: `model_reasoning_effort` in the definition |
| Antigravity (`agy`) | `AGENTS.md`, and `.agents/rules/*.md` | `~/.agents/skills/` | `~/.gemini/config/agents/<name>.md` (and `.agents/agents/<name>.md` per workspace) | yes: `model:` in frontmatter, or `Model` (`flash_lite`, `flash`, `pro`, `inherit`) on `invoke_subagent` | not verified |
| Kiro | `AGENTS.md`, and steering files in `.kiro/steering/` | `~/.kiro/skills/` | `~/.kiro/agents/` (custom agents do not load skills by default) | not verified | not verified |
| a different host | `AGENTS.md` | see the host's documentation | see the host's documentation | not known | not known |

If the skills came as a plugin, the host keeps the skills and the subagent
definitions in the plugin folder, not in the folders of the table. A plugin
update replaces that folder, so do not edit a file there.

## Ready-made guard hooks

Only Claude Code has them: from the plugin, or from `install.sh --agent claude`.
On each other host, follow `reference/hooks.md` in `work-flow`.

## Default tier map

Use this map only if the instruction file, the host settings, and project
memory give no map.

Each tier uses the model of the session. Only the effort changes.

| Host | fast | standard | strong | top |
| ---- | ---- | -------- | ------ | --- |
| Claude Code | `inherit`, `low` | `inherit`, `medium` | `inherit`, `high` | `inherit`, `xhigh` |
| Codex | session model, `low` | session model, `medium` | session model, `high` | session model, `xhigh` |
| Antigravity (`agy`) | `inherit` | `inherit` | `inherit` | `inherit` |
| a different host | the model of the session | the model of the session | the model of the session | the model of the session |

On Antigravity and on a different host, the effort setting is not verified.
If the host has no effort setting, all tiers are the same and routing by
tier is not active. A smaller model for a read-only tier (for example
`haiku` or `sonnet` for `fast` on Claude Code, `flash_lite` on
Antigravity) is opt-in through the `models:` map; see "Why one model" in
`reference/tiers.md`. This file names no other model, because model names
change and are withdrawn.

## Where to find the model settings

These files can hold secrets. Read only the keys named here, with a search
for those keys. Never print a whole file.

- Claude Code: `model`, `availableModels`, and `env` in
  `.claude/settings.local.json`, `.claude/settings.json`, and
  `~/.claude/settings.json`; the variables `ANTHROPIC_MODEL`,
  `ANTHROPIC_DEFAULT_*_MODEL`, `CLAUDE_CODE_SUBAGENT_MODEL`, and
  `CLAUDE_CODE_SUBAGENT_EFFORT`. `CLAUDE_CODE_SUBAGENT_MODEL` overrides the
  model of each subagent, `inherit` too: if it names a smaller model, tell
  the user that it overrides the default map. The user changes the main
  model with `/model` and the main effort with `/effort`. `/usage` shows
  token use.
- Codex: `~/.codex/config.toml`, and the `model` and `model_reasoning_effort`
  lines of each subagent definition. Model names change with releases: if a
  subagent call fails because its model is not available, follow step 6 of
  "Find the models" in `work-route`.
- Antigravity (`agy`): `agy models` lists available models; `invoke_subagent`
  accepts only the aliases `flash_lite`, `flash`, `pro`, and `inherit`. `pro`
  is one fixed model. If the main thread runs on a stronger model than `pro`,
  pass `inherit` for the strong tier. `~/.gemini/config/agents/<name>.md` can
  also set `model:`.
- A different host: ask the user one time. Save the answer in `project.md`.

## Hosts with no subagents

Follow `reference/no-subagents.md` in `work-route`. Give the user its recommendation.
