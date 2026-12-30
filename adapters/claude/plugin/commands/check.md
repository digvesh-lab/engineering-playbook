---
description: Check the exactbee setup. Reports problems and changes nothing.
allowed-tools: Bash(python3 -I "${CLAUDE_PLUGIN_ROOT}/adapters/claude/plugin/check_setup.py":*)
---

Run this command and show its output:

```bash
python3 -I "${CLAUDE_PLUGIN_ROOT}/adapters/claude/plugin/check_setup.py"
```

If `python3` is not found, say that the guard hooks do not run without it.
For each line that starts with `PROBLEM`, give the fix that the line names.
Change nothing. Run a fix only if the user asks for it.
