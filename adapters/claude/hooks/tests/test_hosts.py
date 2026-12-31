import json
import os
import re
import stat
import subprocess

from helpers import HOOKS, SID, TempCase, git

ROOT = os.path.realpath(os.path.join(HOOKS, '..', '..', '..'))
ADAPTERS = os.path.join(ROOT, 'adapters')
ROLES = ('architect', 'reviewer', 'scout', 'worker')
SKILLS = sorted(os.listdir(os.path.join(ROOT, 'skills')))
HOSTS = {'claude': ('.claude/skills', '.claude/agents', '.md'), 'codex': ('.agents/skills', '.codex/agents', '.toml'),
         'agy': ('.agents/skills', '.gemini/config/agents', '.md'), 'kiro': ('.kiro/skills', '.kiro/agents', None)}


def read(*parts):
    with open(os.path.join(ADAPTERS, *parts), encoding='utf-8') as fh:
        return fh.read()


def markdown_agent(text):
    head, body = re.fullmatch(r'---\n(.*?)\n---\n(.*)', text, re.S).groups()
    return dict(re.findall(r'^(\w+): (.+)$', head, re.M)), body.strip()


def listing(folder):
    return sorted(os.listdir(folder)) if os.path.isdir(folder) else []


class SameAgents(TempCase):
    def test_codex_matches_claude(self):
        for role in ROLES:
            fields, body = markdown_agent(read('claude', 'agents', f'flow-{role}.md'))
            text = read('codex', 'agents', f'flow-{role}.toml')
            with self.subTest(role):
                self.assertEqual(re.search(r'developer_instructions = """(.*?)"""', text, re.S).group(1).strip(), body)
                for key, name in (('name', 'name'), ('description', 'description'), ('model_reasoning_effort', 'effort')):
                    self.assertEqual(re.search(rf'^{key} = "(.*)"$', text, re.M).group(1), fields[name])

    def test_neutral_roles_match_claude(self):
        for role in ROLES:
            fields, body = markdown_agent(read('claude', 'agents', f'flow-{role}.md'))
            with open(os.path.join(ROOT, 'skills', 'work-route', 'roles', f'flow-{role}.md'), encoding='utf-8') as fh:
                neutral, neutral_body = markdown_agent(fh.read())
            with self.subTest(role):
                self.assertEqual(neutral_body, body.replace('Bash', 'the shell'))
                self.assertEqual([neutral[k] for k in ('name', 'description', 'effort')],
                                 [fields[k] for k in ('name', 'description', 'effort')])
                self.assertEqual(neutral['access'], 'edit' if 'Edit' in fields['tools'] else 'read-only')

    def test_agy_matches_claude(self):
        for role in ROLES:
            fields, body = markdown_agent(read('claude', 'agents', f'flow-{role}.md'))
            agy_fields, agy_body = markdown_agent(read('agy', 'agents', f'flow-{role}.md'))
            with self.subTest(role):
                self.assertEqual(agy_body.replace('Use `run_command` only', 'Use Bash only'), body)
                self.assertEqual((agy_fields['name'], agy_fields['description']), (fields['name'], fields['description']))


class HomeCase(TempCase):
    def setUp(self):
        super().setUp()
        self.home = os.path.join(self.tmp, 'home')
        os.makedirs(self.home)
        self.vars = {'HOME': self.home, 'PATH': os.environ['PATH']}

    def run_script(self, *args):
        return subprocess.run(args, env=self.vars, capture_output=True, text=True)

    def install(self, host, *args):
        return self.run_script(os.path.join(ROOT, 'install.sh'), '--agent', host, *args)

    def at(self, path):
        return listing(os.path.join(self.home, path))


class Installer(HomeCase):
    def test_install_and_uninstall_for_each_host(self):
        for host, (skills, agents, suffix) in HOSTS.items():
            with self.subTest(host):
                self.assertEqual(self.install(host).returncode, 0)
                self.assertEqual(self.at(skills), SKILLS)
                self.assertEqual(self.at(agents), [f'flow-{r}{suffix}' for r in ROLES] if suffix else [])
                self.assertEqual(self.install(host, '--uninstall').returncode, 0)
                self.assertEqual((self.at(skills), self.at(agents)), ([], []))


class Switch(HomeCase):
    def setUp(self):
        super().setUp()
        bin_dir = os.path.join(self.tmp, 'bin')
        os.makedirs(bin_dir)
        claude = os.path.join(bin_dir, 'claude')
        with open(claude, 'w', encoding='utf-8') as fh:
            fh.write(f'#!/bin/sh\necho "$@" >> {self.tmp}/calls\n')
        os.chmod(claude, os.stat(claude).st_mode | stat.S_IXUSR)
        self.vars['PATH'] = bin_dir + os.pathsep + self.vars['PATH']
        self.install('claude')

    def switch(self, *args):
        return self.run_script(os.path.join(ADAPTERS, 'claude', 'plugin', 'switch.sh'), *args)

    def open_session(self):
        folder = os.path.join(self.home, '.local', 'state', 'work-flow-guard')
        os.makedirs(folder)
        with open(os.path.join(folder, SID + '.json'), 'w', encoding='utf-8') as fh:
            json.dump({'repos': []}, fh)

    def test_there_and_back(self):
        self.assertEqual(self.switch('to-plugin').returncode, 0)
        self.assertEqual(self.at('.claude/skills'), [])
        self.assertEqual(self.switch('back').returncode, 0)
        self.assertEqual(self.at('.claude/skills'), SKILLS)

    def test_an_open_session_stops_the_switch(self):
        self.open_session()
        for direction in ('to-plugin', 'back'):
            out = self.switch(direction)
            self.assertEqual(out.returncode, 1)
            self.assertIn(SID, out.stderr)
        self.assertEqual(self.at('.claude/skills'), SKILLS)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, 'calls')))
        self.assertEqual(self.switch('to-plugin', '--force').returncode, 0)
        self.assertEqual(self.at('.claude/skills'), [])

    def test_wrong_arguments(self):
        for args in ((), ('other',), ('back', '--other')):
            self.assertEqual(self.switch(*args).returncode, 2)


class Version(TempCase):
    def commit(self, version, skill):
        os.makedirs(os.path.join(self.tmp, '.claude-plugin'), exist_ok=True)
        os.makedirs(os.path.join(self.tmp, 'skills'), exist_ok=True)
        with open(os.path.join(self.tmp, '.claude-plugin', 'plugin.json'), 'w', encoding='utf-8') as fh:
            json.dump({'version': version}, fh)
        with open(os.path.join(self.tmp, 'skills', 'a.md'), 'w', encoding='utf-8') as fh:
            fh.write(skill)
        git(self.tmp, 'add', '-A')
        git(self.tmp, 'commit', '-q', '--allow-empty', '-m', 'x')

    def check(self, base='main'):
        script = os.path.join(ADAPTERS, 'claude', 'plugin', 'check_version.py')
        return subprocess.run(['python3', script, base], cwd=self.tmp, capture_output=True, text=True).returncode

    def test_a_change_needs_a_higher_version(self):
        git(self.tmp, 'init', '-q', '-b', 'main')
        self.commit('0.9.0', 'one')
        git(self.tmp, 'switch', '-q', '-c', 'work')
        self.assertEqual(self.check(), 0)
        self.commit('0.9.0', 'two')
        self.assertEqual(self.check(), 1)
        self.commit('0.8.0', 'two')
        self.assertEqual(self.check(), 1)
        self.commit('0.10.0', 'two')
        self.assertEqual(self.check(), 0)
        self.assertEqual(self.check('missing'), 2)
