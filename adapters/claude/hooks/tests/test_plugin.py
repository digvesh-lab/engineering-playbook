import json
import os
import subprocess
import sys

from helpers import HOOKS, SID, TempCase

import install_hooks

ROOT = os.path.realpath(os.path.join(HOOKS, '..', '..', '..'))
PLUGIN = os.path.join(ROOT, 'adapters', 'claude', 'plugin')
sys.path.insert(0, PLUGIN)

import check_setup  # noqa: E402


def load(*parts):
    with open(os.path.join(ROOT, *parts), encoding='utf-8') as fh:
        return json.load(fh)


class PluginFiles(TempCase):
    def test_hook_events_match_the_installer(self):
        hooks = load('adapters', 'claude', 'plugin', 'hooks.json')['hooks']
        found = [(event, g.get('matcher')) for event, groups in hooks.items() for g in groups]
        self.assertCountEqual(found, install_hooks.EVENTS)

    def test_hook_command_runs_the_guard_of_the_plugin(self):
        hooks = load('adapters', 'claude', 'plugin', 'hooks.json')['hooks']
        command = hooks['UserPromptSubmit'][0]['hooks'][0]['command']
        data = {'hook_event_name': 'UserPromptSubmit', 'session_id': SID, 'cwd': self.tmp,
                'prompt': '/exactbee:work-flow x'}
        out = subprocess.run(['bash', '-c', command], input=json.dumps(data), capture_output=True, text=True,
                             env={**os.environ, **self.env, 'CLAUDE_PLUGIN_ROOT': ROOT}, check=True).stdout
        self.assertIn(os.path.join(ROOT, 'skills', 'work-flow', 'reference'), out)

    def test_every_agent_is_in_the_manifest(self):
        agents = sorted(os.listdir(os.path.join(ROOT, 'adapters', 'claude', 'agents')))
        self.assertEqual(sorted(os.path.basename(a) for a in load('.claude-plugin', 'plugin.json')['agents']), agents)


class CheckSetup(TempCase):
    def test_the_package_is_complete(self):
        self.assertEqual(check_setup.package_problems(ROOT), [])

    def test_missing_files_are_reported(self):
        self.assertEqual(len(check_setup.package_problems(self.tmp)), 1)
        os.makedirs(os.path.join(self.tmp, '.claude-plugin'))
        with open(os.path.join(self.tmp, '.claude-plugin', 'plugin.json'), 'w', encoding='utf-8') as fh:
            json.dump({'agents': ['./a.md'], 'hooks': './h.json'}, fh)
        self.assertEqual(len(check_setup.package_problems(self.tmp)), 4)

    def test_old_install(self):
        home = self.env['CLAUDE_HOME']
        self.assertEqual(check_setup.old_install_problems(home), [])
        os.makedirs(os.path.join(home, 'skills', 'work-flow'))
        os.makedirs(os.path.join(home, 'agents'))
        open(os.path.join(home, 'agents', 'flow-worker.md'), 'w').close()
        install_hooks.install(os.path.join(home, 'settings.json'), install_hooks.guard_path())
        self.assertEqual(len(check_setup.old_install_problems(home)), 3)

    def test_session_ids_of_runs(self):
        runs = os.path.join(self.tmp, '.agents', 'work-flow', 'runs')
        os.makedirs(runs)
        for name, line in {'good.md': f'session: {SID}', 'number.md': 'session: 513857762014',
                           'none.md': 'type: bug', 'none.notes.md': '',
                           'done.md': 'steps:\n  remember: passed (auto)',
                           'aborted.md': 'steps:\n  build: aborted'}.items():
            with open(os.path.join(runs, name), 'w', encoding='utf-8') as fh:
                fh.write(line + '\n')
        found = check_setup.run_problems(self.tmp)
        self.assertEqual([p.split()[3] for p in found], ['none', 'number'])
