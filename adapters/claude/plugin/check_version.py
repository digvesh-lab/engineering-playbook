#!/usr/bin/env python3
"""Fail if the plugin changed since a git ref and its version did not go up. Usage: check_version.py <base ref>"""
import json
import subprocess
import sys

MANIFEST = '.claude-plugin/plugin.json'
SHIPPED = ('skills', 'adapters/claude/agents', 'adapters/claude/hooks', 'adapters/claude/plugin', '.claude-plugin',
           ':(exclude)adapters/claude/hooks/tests')


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True)


def version_at(ref):
    shown = git('show', f'{ref}:{MANIFEST}')
    return json.loads(shown.stdout)['version'] if shown.returncode == 0 else None


def as_numbers(version):
    return tuple(int(part) for part in version.split('.'))


def main(argv):
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    merge_base = git('merge-base', argv[1], 'HEAD')
    if merge_base.returncode != 0:
        print(merge_base.stderr, file=sys.stderr)
        return 2
    base = merge_base.stdout.strip()
    changed = git('diff', '--name-only', base, 'HEAD', '--', *SHIPPED).stdout.split()
    old, new = version_at(argv[1]), version_at('HEAD')
    if not changed or old is None or as_numbers(new) > as_numbers(old):
        print(f'OK version {old} -> {new}, {len(changed)} plugin files changed')
        return 0
    print(f'ERROR {len(changed)} plugin files changed, but the version is still {new} (base: {old}). '
          f'Raise "version" in {MANIFEST}, or users do not get the update.')
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
