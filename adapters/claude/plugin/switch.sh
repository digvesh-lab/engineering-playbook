#!/usr/bin/env bash
# Changes Claude Code between the linked install (install.sh) and the exactbee plugin.
# Run it from the clone that install.sh linked. Usage: switch.sh to-plugin|back [--force]
# It stops while a work-flow session is open, because that session uses the files that a switch removes.
# The progress band and the decisions pane are not part of the plugin yet and stay as they are.
set -euo pipefail
src="$(cd "$(dirname "$(realpath "${BASH_SOURCE[0]}")")/../../.." && pwd)"
plugin=exactbee@exactbee

command -v claude >/dev/null || { echo "claude is not installed" >&2; exit 1; }

usage() { echo "usage: switch.sh to-plugin|back [--force]" >&2; exit 2; }
[[ "${1:-}" == to-plugin || "${1:-}" == back ]] || usage
[[ $# -eq 1 || ( $# -eq 2 && "$2" == --force ) ]] || usage

shopt -s nullglob
open=("${XDG_STATE_HOME:-$HOME/.local/state}"/work-flow-guard/*.json)  # the guard hooks write 1 file for each open session
if [[ ${#open[@]} -gt 0 && "${2:-}" != --force ]]; then
  echo "Nothing changed. ${#open[@]} work-flow session(s) are open:" >&2
  for file in "${open[@]}"; do echo "  $(basename "$file" .json)" >&2; done
  echo "End them and run this again. If a session in the list crashed, use --force." >&2
  exit 1
fi

case "$1" in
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
esac
