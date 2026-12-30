#!/usr/bin/env bash
# Changes Claude Code between the linked install (install.sh) and the exactbee plugin.
# Run it from the clone that install.sh linked. Usage: switch.sh to-plugin|back
# The progress band and the decisions pane are not part of the plugin yet and stay as they are.
set -euo pipefail
src="$(cd "$(dirname "$(realpath "${BASH_SOURCE[0]}")")/../../.." && pwd)"
plugin=exactbee@exactbee

command -v claude >/dev/null || { echo "claude is not installed" >&2; exit 1; }

case "${1:-}" in
  to-plugin)
    claude plugin marketplace add "$src"
    claude plugin install "$plugin"
    claude plugin enable "$plugin" >/dev/null 2>&1 || true  # a second switch finds it disabled
    "$src/install.sh" --agent claude --uninstall
    [[ ! -e "${CLAUDE_HOME:-$HOME/.claude}/skills/work-flow" ]] ||
      echo "warning: a linked install from a different clone is still active; run its install.sh --uninstall" >&2
    echo "The plugin is active in the next session: /exactbee:work-flow. To go back: $0 back"
    ;;
  back)
    "$src/install.sh" --agent claude
    claude plugin disable "$plugin"
    echo "The linked install is active in the next session: /work-flow."
    ;;
  *) echo "usage: switch.sh to-plugin|back" >&2; exit 2 ;;
esac
