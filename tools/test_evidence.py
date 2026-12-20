"""Replay the audit failures in a disposable checkout."""
from pathlib import Path
import json, shutil, subprocess, sys, tempfile

with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)/'repo'
    shutil.copytree(Path(__file__).resolve().parents[1],root,
                    ignore=shutil.ignore_patterns('.git','__pycache__','node_modules'))

    def run(*args, errors=()):
        result = subprocess.run([sys.executable,'tools/workspace.py',*args],cwd=root,
                                capture_output=True,text=True)
        if bool(result.returncode) != bool(errors) or any(x not in result.stderr for x in errors):
            raise AssertionError((args,errors,result.stderr))
        return result.stderr

    def mutate(path, edit, *errors):
        old = path.read_bytes()
        data = json.loads(old)
        edit(data)
        path.write_text(json.dumps(data))
        try:
            return run('build',errors=errors)
        finally:
            path.write_bytes(old)
            run('build')

    run('check')
    for cat in (root/'products').glob('*/catalog.json'):
        data = json.loads(cat.read_bytes())
        if not data.get('example'):
            continue
        for r in data['records']:
            if 'rule_id' in r:
                assert '*' not in r['areas']
        original=cat.read_bytes()
        data['areas']['profile']='Profil'
        cat.write_text(json.dumps(data))
        run('build')
        card=(cat.parent/'areas/profile.md').read_text()
        assert not any(r['rule_id'] in card for r in data['records'] if 'rule_id' in r)
        cat.write_bytes(original)
        run('build')
        orphan = cat.parent/'invariants/INV-099.md'
        orphan.parent.mkdir(exist_ok=True)
        orphan.write_text('# INV-099')
        run('check',errors=['Katalogda yok','INV-099'])
        orphan.unlink()
        if any('rule_id' in r for r in data['records']):
            def wrong_test(d):
                next(r for r in d['records'] if 'rule_id' in r)['tests']=['README.md']
            mutate(cat,wrong_test,'Geçersiz test kaynağı')
    cat=root/'products/rebirth-finance/catalog.json'
    if cat.exists() and json.loads(cat.read_bytes()).get('example'):
        media=root/'examples/rebirth-finance/visuals'
        expected=('VIS-002','VIS-017','SUM-005','CATALOG.md')
        log=mutate(cat,lambda d:d.update(stale=['VIS-002']),*expected)
        assert all(k not in log for k in ('VIS-009','VIS-010','VIS-018','SUM-014'))
        mutate(media/'index.json',lambda d:d['assets'][1].update(status='stale'),*expected)
        def swap(d):
            a,b=[next(k for k,v in d.items() if v==i) for i in ('VIS-002','VIS-004')]
            d[a],d[b]=d[b],d[a]
        mutate(media/'ids.json',swap,'VIS-002','VIS-004')
        def loop(d):
            d['assets'][1]['sources']=['VIS-017']
        mutate(media/'index.json',loop,'Döngüsel')
        mutate(media/'index.json',lambda d:d['assets'][-2].update(usage='public'),'izin VIS-002')
        p=media/'mobile/transfer/qr/pending.png'
        old=p.read_bytes()
        shutil.copyfile(p.with_name('completed.png'),p)
        run('check',errors=expected)
        run('build',errors=expected)
        assert 'Kullanıma kapalı' in (root/'disciplines/visuals/mobile.md').read_text()
        assert 'İNCELE · İç katalog' in (root/'disciplines/marketing/README.md').read_text()
        p.write_bytes(old)
        run('build')
        print('Görsel değişimi, kimlik, eskime, izin, döngü ve bağlı katalog kontrolleri geçti.')
    cat=root/'products/sergi/catalog.json'
    if cat.exists() and json.loads(cat.read_bytes()).get('example'):
        src=root/'examples/sergi/policy.js'
        old=src.read_bytes()
        src.write_bytes(old.replace(b'2027-01-01',b'2026-12-01'))
        run('check',errors=['ART-01','ART-02','catalog.html'])
        src.write_bytes(old)
    run('check')
    print('Kayıtsız kural, test yolu, kaynak sürümü ve alan kapsamı denetimi tamamlandı.')
