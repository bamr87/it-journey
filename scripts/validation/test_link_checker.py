#!/usr/bin/env python3
"""Simple test harness for LinkHealthGuardian.parse_results

This test writes a minimal Lychee JSON result into the output folder and
verifies the parser extracts basic statistics.
"""
import json
import os
import importlib.util


def load_guardian_from_current_repo():
    repo_file = os.path.join(os.path.dirname(__file__), 'link-checker.py')
    spec = importlib.util.spec_from_file_location('link_checker', repo_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.LinkHealthGuardian


def test_parse_empty_results(tmp_dir='/tmp/link-check-test'):
    os.makedirs(tmp_dir, exist_ok=True)
    # Minimal lychee v3.0 result format (fail_map dict)
    sample = {
        "fail_map": {
            "pages/guide.md": [
                {"url": "https://dead.example.com", "status": "404 Not Found"}
            ]
        },
        "total": 2,
        "successful": 1,
        "failures": 1
    }

    results_file = os.path.join(tmp_dir, 'lychee_results.json')
    with open(results_file, 'w') as f:
        json.dump(sample, f)

    LinkHealthGuardian = load_guardian_from_current_repo()
    config = {'output_dir': tmp_dir}
    guardian = LinkHealthGuardian(config)
    ok = guardian.parse_results()
    print('parse_results ->', ok)
    print('results:', guardian.results)
    assert ok is True
    assert guardian.results['broken_links'] == 1
    assert guardian.results['total_links'] == 2
    assert guardian.results['successful_links'] == 1


def test_run_lychee_requests_json_format(tmp_dir='/tmp/link-check-test-fmt'):
    import subprocess
    from unittest import mock
    LinkHealthGuardian = load_guardian_from_current_repo()
    guardian = LinkHealthGuardian({'output_dir': tmp_dir})
    seen = {}

    def fake_run(cmd, **kw):
        seen['cmd'] = cmd
        return subprocess.CompletedProcess(cmd, 2, stdout='', stderr='')

    with mock.patch.object(subprocess, 'run', fake_run):
        guardian.run_lychee(['.'])
    cmd = seen['cmd']
    assert cmd[cmd.index('--format') + 1] == 'json'


def test_run_lychee_loads_repo_config(tmp_dir='/tmp/link-check-test-cfg'):
    # lychee auto-loads only `lychee.toml`; `.lychee.toml` is read only when
    # passed with --config. Without it root_dir, remap, exclude_path and exclude are
    # silently ignored (bamr87/bamr87#1130).
    import subprocess
    from unittest import mock
    LinkHealthGuardian = load_guardian_from_current_repo()
    guardian = LinkHealthGuardian({'output_dir': tmp_dir})
    seen = {}

    def fake_run(cmd, **kw):
        seen['cmd'] = cmd
        return subprocess.CompletedProcess(cmd, 2, stdout='', stderr='')

    with mock.patch.object(subprocess, 'run', fake_run):
        guardian.run_lychee(['.'])
    cmd = seen['cmd']
    assert '--config' in cmd, cmd
    config_path = cmd[cmd.index('--config') + 1]
    assert os.path.basename(config_path) == '.lychee.toml', config_path
    assert os.path.isfile(config_path), config_path


REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def _site_url():
    # _config.yml `url:` is the address root-relative links must resolve to.
    import re
    with open(os.path.join(REPO_ROOT, '_config.yml')) as f:
        for line in f:
            m = re.match(r"""^url\s*:\s*(?:&\w+\s+)?['"]?([^'"\s#]+)""", line)
            if m:
                return m.group(1).rstrip('/')
    raise AssertionError('_config.yml has no url:')


def test_lychee_config_sends_only_root_relative_links_to_site():
    # Root-relative links (`/about/`) must resolve to the live site, but plain
    # relative links (`foo.md`) must keep resolving against their own file.
    # `base_url` cannot do both: lychee resolves EVERY relative link against
    # it, so `foo.md` became https://it-journey.dev/foo.md and ~700 working
    # file links were reported as 404 (bamr87/bamr87#1130). The config uses a
    # sentinel `root_dir` plus a `remap` of exactly that prefix instead.
    import tomllib
    with open(os.path.join(REPO_ROOT, '.lychee.toml'), 'rb') as f:
        cfg = tomllib.load(f)
    assert 'base_url' not in cfg and 'base' not in cfg, cfg.get('base_url', cfg.get('base'))
    root_dir = cfg['root_dir']
    assert os.path.isabs(root_dir), root_dir
    remaps = [r.split() for r in cfg.get('remap', [])]
    targets = {pattern: target for pattern, target in remaps}
    pattern = '^file://' + root_dir.rstrip('/') + '/(.*)$'
    assert targets.get(pattern) == _site_url() + '/$1', targets


def test_lychee_resolves_links_with_repo_config(tmp_dir='/tmp/link-check-test-resolve'):
    # End to end against the real lychee binary (skipped where it is absent):
    # `--dump` prints each link as lychee will check it.
    import shutil
    import subprocess
    lychee = shutil.which('lychee')
    if not lychee:
        try:
            import pytest
            pytest.skip('lychee not installed')
        except ImportError:
            print('SKIP test_lychee_resolves_links_with_repo_config: lychee not installed')
            return
    os.makedirs(os.path.join(tmp_dir, 'sub'), exist_ok=True)
    page = os.path.join(tmp_dir, 'page.md')
    with open(page, 'w') as f:
        f.write('[a](/quests/0000/x/)\n[b](sub/x.md)\n')
    out = subprocess.run(
        [lychee, '--config', os.path.join(REPO_ROOT, '.lychee.toml'), '--dump', page],
        capture_output=True, text=True, check=True,
    ).stdout.split()
    assert _site_url() + '/quests/0000/x' in out, out
    assert 'file://' + os.path.join(tmp_dir, 'sub', 'x.md') in out, out


def test_unparseable_results_are_not_a_clean_scan(tmp_dir='/tmp/link-check-test-bad'):
    os.makedirs(tmp_dir, exist_ok=True)
    with open(os.path.join(tmp_dir, 'lychee_results.json'), 'w') as f:
        f.write('# Markdown, not JSON\n')
    LinkHealthGuardian = load_guardian_from_current_repo()
    guardian = LinkHealthGuardian({'output_dir': tmp_dir})
    assert guardian.parse_results() is False
    guardian.determine_scope_files = lambda: ['.']
    guardian.run_lychee = lambda files: True
    assert guardian.run() is False


if __name__ == '__main__':
    test_parse_empty_results()
    test_run_lychee_requests_json_format()
    test_run_lychee_loads_repo_config()
    test_lychee_config_sends_only_root_relative_links_to_site()
    test_lychee_resolves_links_with_repo_config()
    test_unparseable_results_are_not_a_clean_scan()
