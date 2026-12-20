"""Exercise product discovery without editing the real workspace."""
from pathlib import Path
import subprocess, sys, tempfile, shutil, json
from urllib.parse import unquote
import re

def targets(path):
    return {(path.parent / unquote(s)).resolve() for s in re.findall(r'\]\(([^)]+)\)',path.read_text()) if not s.startswith('https://')}

with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)/'test'
    shutil.copytree(Path(__file__).resolve().parents[1],root,ignore=shutil.ignore_patterns('.git','__pycache__','node_modules'))
    def run(*args,fail=False):
        r=subprocess.run([sys.executable,'tools/workspace.py',*args],cwd=root,capture_output=True,text=True)
        if (r.returncode==0)==fail: raise RuntimeError((args,r.stdout,r.stderr))
    run('check')
    run('new','sergi-test','Sergi rehberi')
    run('new','sergi-test','Kopya',fail=True)
    cat=root/'products/sergi-test/catalog.json'
    p=json.loads(cat.read_text())
    src=cat.parent/'notes.md'
    src.write_text('# Deney')
    p['records']=[dict(title='Açılış gözlemi',path=src.relative_to(root).as_posix(),areas=['general'],disciplines=['research','design'])]
    cat.write_text(json.dumps(p))
    run('check',fail=True)
    run('build')
    run('check')
    card=cat.parent/'areas/general.md'
    assert card in targets(root/'README.md')
    for d in ('research','design'):
        view=root/f'disciplines/{d}/README.md'
        assert src in targets(card)&targets(view)
        assert card in targets(view) and view in targets(card)
    # Independent product and discipline views must resolve to the same source.
    p['areas']['other']='Diğer'
    for kind,rid in [('business-rules','RULE-EX-001'),('invariants','INV-001')]:
        doc=cat.parent/(rid+'.md')
        doc.write_text('# '+rid)
        p['records'].append(dict(title='Örnek',rule_id=rid,path=doc.relative_to(root).as_posix(),
                                 areas=['general'],disciplines=[kind],tests=[]))
        cat.write_text(json.dumps(p))
        run('build')
        view=root/f'disciplines/{kind}/README.md'
        assert doc in targets(view)&targets(card)&targets(cat.parent/'README.md')
        assert doc not in targets(cat.parent/'areas/other.md')
        assert 'Test kaydı yok' in view.read_text()
        assert view in targets(root/'README.md') and card in targets(view)
    for bad in [dict(tests=['missing.py']),dict(rule_id='RULE-001'),
                dict(disciplines=['business-rules','invariants'])]:
        broken=p['records'][:-1]+[dict(p['records'][-1],**bad)]
        cat.write_text(json.dumps(dict(p,records=broken)))
        run('build',fail=True)
    cat.write_text(json.dumps(dict(p,records=p['records']+[p['records'][-1]])))
    run('build',fail=True)
    cat.write_text(json.dumps(p))
    run('check')
    print('İş kuralı ve değişmez ayrımı, alan kapsamı, eksik test ve kimlik kontrolleri geçti.')
    src.unlink()
    run('check',fail=True)
    print('Sektör dışı örnek, çift yön, eski dizin, eksik kaynak ve kopya kimlik kontrolleri geçti.')

    # Copying the shared layer without any pilot must still produce a usable workspace.
    shutil.rmtree(root/'examples',ignore_errors=True)
    shutil.rmtree(root/'products')
    run('build')
    run('check')
    run('new','arsiv','Kent arşivi')
    run('check')
    print('Örneksiz başlangıç ve yeni proje geçti.')
