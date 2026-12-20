"""Run catalogued tests and reference captures for every product. No approvals."""
import json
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


def products(output):
    from workspace import read_catalog
    from visuals import source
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
        if data['ids']:
            run(sys.executable, 'tools/visuals.py', pid, str(output / pid))
            report = json.loads((output / pid / 'report.json').read_text())
            check_captures(data, source(pid, data), report)


if __name__ == '__main__':
    if sys.flags.optimize:
        raise SystemExit('Doğrulama için Python assert etkin olmalı.')
    run(sys.executable, 'tools/workspace.py', 'check')
    for test in sorted((ROOT / 'tools').glob('test_*.py')):
        run(sys.executable, str(test.relative_to(ROOT)))
    with tempfile.TemporaryDirectory() as temp:
        products(Path(temp))
    run(sys.executable, 'tools/workspace.py', 'check')
