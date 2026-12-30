# Engineering Playbook: instructions for agents that work on this repository

This repository holds agent skills (`skills/`), subagent definitions and host
adapters (`adapters/<host>/`), and `install.sh`. `README.md` is for people.
Read it only when you change the install, a table in it, or the wiring.

## Before you change a skill

Load `skill-standards` (`skills/skill-standards/SKILL.md`). It has the rules
for frontmatter, descriptions, the body, the language, and the wiring list.
Do not edit a file in `skills/work-flow/borrowed/`. Only `/work-borrow-update` changes it.

## Checks

Run these before you say that a change is done:

```bash
python3 skills/skill-standards/scripts/check.py skills      # skill rules; 0 ERROR lines
python3 -m pytest -q adapters/claude/hooks/tests            # the guard hooks
```

Run the hook tests only when you change `adapters/claude/hooks/`. The check
script does not check the wiring. Search for the name of a similar skill
(`rg -n work-research skills README.md`) and confirm each place.

## Where things are

| You change | Also change |
| ---------- | ----------- |
| a step or helper skill | the places in "Wiring" in `skill-standards` |
| a subagent in `adapters/claude/agents/` | the same subagent in `adapters/agy/agents/` and `adapters/codex/agents/` |
| the guard logic | `adapters/claude/hooks/work_flow_lib.py` (decisions), `work_flow_guard.py` (hook entry), and a test in `tests/` |
| the hook events | `EVENTS` in `adapters/claude/hooks/install_hooks.py`, `test_install.py`, and `adapters/claude/plugin/hooks.json` |
| a file of the plugin | `.claude-plugin/plugin.json`; raise its `version` for each release |

## Rules

- Skills name no agent product and no model. Use "the host" and the tiers.
- Write in the style of `skills/work-flow/reference/language.md`.
- Keep each `SKILL.md` at 200 lines or fewer. Move detail to `reference/`
  with a "read it when" line.
- The guard hooks run on each tool call of each session. Keep the path that
  exits early free of imports, git calls, and file reads that it does not need.
