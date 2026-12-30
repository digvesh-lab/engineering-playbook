#!/usr/bin/env python3
"""Report problems in the exactbee setup. Reads only. Exit 1 if there is a problem."""
import json
import os
import re
import shutil
import sys

ROOT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'adapters', 'claude', 'hooks'))

import work_flow_lib as lib  # noqa: E402

UUID_RE = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}')


def read_json(path):
    try:
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def package_problems(root):
    manifest = read_json(os.path.join(root, '.claude-plugin', 'plugin.json'))
    if not manifest:
        return ['the plugin manifest is missing or not valid. Install the plugin again.']
    named = [*manifest.get('agents', []), *manifest.get('commands', []), manifest.get('hooks', ''),
             './adapters/claude/hooks/work_flow_guard.py', './skills/work-flow/SKILL.md']
    return [f'{p} is missing from the plugin. Install the plugin again.'
            for p in named if not p or not os.path.isfile(os.path.join(root, p))]


def old_install_problems(home):
    out = []
    if os.path.exists(os.path.join(home, 'skills', 'work-flow')):
        out.append(f'an old copy of the skills is active in {home}/skills. Run switch.sh to-plugin from the clone.')
    if os.path.exists(os.path.join(home, 'agents', 'flow-worker.md')):
        out.append(f'an old copy of the subagents is active in {home}/agents. Run switch.sh to-plugin from the clone.')
    if 'work_flow_guard.py' in json.dumps(read_json(os.path.join(home, 'settings.json')).get('hooks') or {}):
        out.append('the guard hooks are also in settings.json, so each check runs twice. '
                   'Run switch.sh to-plugin from the clone.')
    return out


def run_problems(cwd):
    return [f'the open run {run.slug} has no valid session id. Run work-flow resume {run.slug}.'
            for run in lib.load_runs(cwd)
            if not run.aborted and not run.done('remember')
            and not UUID_RE.fullmatch(lib.field(run.text, 'session') or '')]


def tool_problems():
    needed = {'git': 'work-flow needs it.', 'gh': 'work-flow cannot open a pull request or an issue without it.'}
    return [f'{tool} is not installed. {why}' for tool, why in needed.items() if not shutil.which(tool)]


def main():
    home = os.environ.get('CLAUDE_CONFIG_DIR') or os.path.join(os.path.expanduser('~'), '.claude')
    problems = [*package_problems(ROOT), *old_install_problems(home), *run_problems(os.getcwd()), *tool_problems()]
    for problem in problems:
        print(f'PROBLEM {problem}')
    if not problems:
        print('OK the exactbee setup has no problem.')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
