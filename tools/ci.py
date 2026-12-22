"""Run catalogued tests and reference captures for every product. No approvals."""
import json
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def run(*command):
    print('+', *command, flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def test_command(path):
    if path.suffix == '.py':
        return [sys.executable, str(path)]
    if path.suffix in {'.mjs', '.js', '.cjs'}:
        return ['node', '--test', str(path)]
    if path.suffix == '.sh':
        return ['bash', str(path)]
    raise SystemExit(f'Çalıştırıcı tanımlanmalı: {path}')


def check_captures(data, root, report):
    expected = {Path(r['path']).relative_to(root).as_posix()
                for r in data['ids'].values()}
    missing = expected.difference(report['files'])
    if not report['profile_match'] or missing:
        raise SystemExit(f'Profil veya görsel kapsamı eksik: {sorted(missing)}')
    print(f'{root} · {len(expected)} kayıtlı görsel doğrulandı', flush=True)


def scope(paths):
    # Only known documentation is cheap. Renames are compared as delete + add.
    if paths and all(p in ('AGENTS.md', 'README.md') or
                     (p.startswith(('workspace/', 'docs/')) and p.endswith('.md')
                      and not p.startswith('docs/v1.0/')) for p in paths):
        return 'docs'
    if paths and all(p.startswith(('apps/', 'examples/')) and
                     p.endswith(('.py', '.js', '.ts', '.go', '.rs', '.java'))
                     for p in paths):
        return 'behavior'
    return 'reference'


def event_scope():
    event = os.environ.get('GITHUB_EVENT_NAME')
    if event not in ('pull_request', 'push'):
        return 'reference'
    payload = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())
    before = payload['before'] if event == 'push' else payload['pull_request']['base']['sha']
    git = ['git', '-c', f'safe.directory={ROOT}']
    try:
        parent = subprocess.check_output([*git, 'rev-parse', 'HEAD^1'], cwd=ROOT, text=True).strip()
        if before == parent:
            names = subprocess.check_output([*git, 'diff', '--no-renames', '--name-only',
                                             '-z', parent, 'HEAD'], cwd=ROOT)
            return scope(os.fsdecode(names).rstrip('\0').split('\0'))
    except subprocess.CalledProcessError:
        pass
    return 'reference'


def products(output, reference):
    from workspace import read_catalog
    from visuals import source
    if reference:
        run(sys.executable, 'tools/visuals.py', '--profile')
    for catalog in sorted((ROOT / 'products').glob('*/catalog.json')):
        pid, data = read_catalog(catalog.relative_to(ROOT))
        records = data['records']
        tests = {Path(test) for record in records for test in record.get('tests', [])}
        if not tests and not data['ids']:
            print(pid, 'çalıştırılabilir kanıt yok, ürün testi yapılmadı')
            continue
        print('Ürün', pid, flush=True)
        for path in sorted(tests):
            if path.is_absolute() or not (ROOT / path).resolve().is_relative_to(ROOT):
                raise SystemExit(f'Depo dışı test yolu: {path}')
            run(*test_command(path))
            if path.as_posix() == 'examples/rebirth-finance/tests/p04.py':
                run(*test_command(path), '--combined')
        if reference and data['ids']:
            run(sys.executable, 'tools/visuals.py', pid, str(output / pid))
            report = json.loads((output / pid / 'report.json').read_text())
            check_captures(data, source(pid, data), report)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--scope', action='store_true')
    parser.add_argument('--mode', choices=['docs', 'behavior', 'reference'], default='reference')
    args = parser.parse_args()
    if args.scope:
        print(event_scope())
        sys.exit()
    if sys.flags.optimize:
        raise SystemExit('Doğrulama için Python assert etkin olmalı.')
    run(sys.executable, 'tools/workspace.py', 'check')
    if args.mode == 'docs':
        sys.exit()
    if args.mode == 'reference':
        for test in sorted((ROOT / 'tools').glob('test_*.py')):
            run(sys.executable, str(test.relative_to(ROOT)))
    with tempfile.TemporaryDirectory() as temp:
        products(Path(temp), args.mode == 'reference')
    run(sys.executable, 'tools/workspace.py', 'check')
