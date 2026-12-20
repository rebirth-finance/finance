"""Test discovery, render comparisons and task measurement without changing the repo."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
sys.dont_write_bytecode=True
from task import pin, record, summary
from visuals import compare

ROOT=Path(__file__).resolve().parents[1]


def reject(fn,*args):
    try:
        fn(*args)
    except SystemExit:
        return
    raise AssertionError(args)


def run():
    line="Başlangıç commit'i: "+'a'*40
    assert pin(line)=='a'*40
    for bad in [line+'\n'+line,line[:-1],'','main']:
        reject(pin,bad)
    data=dict(model='test',commit=pin(line),events=[])
    for i,event in enumerate('start wait resume first guide fix relay'.split()):
        record(data,event,'test',f'2026-12-20T00:00:0{i}+00:00')
    s=summary(data)
    assert s['first_seconds']==3 and s['wait_seconds']==1 and s['escaped'] is None
    assert s['corrections']==s['guidance']==s['handoffs']==1
    reject(record,data,'first','duplicate','2026-12-20T00:00:07+00:00')
    reject(record,data,'resume','invalid','2026-12-20T00:00:07+00:00')
    record(data,'accept','test','2026-12-20T00:00:07+00:00')
    record(data,'escaped','test','2026-12-20T00:00:08+00:00')
    assert summary(data)['escaped']==1
    print('Sürüm ve ölçüm kontrolleri geçti.')
    finance=ROOT/'products/rebirth-finance'
    if (finance/'catalog.json').exists() and json.loads((finance/'catalog.json').read_text()).get('example'):
        def query(key):
            return json.loads(subprocess.check_output([sys.executable,'tools/workspace.py','impact','rebirth-finance',key],cwd=ROOT))
        q=query('VIS-002')
        assert set(q['assets'])=={'VIS-002','SUM-005','VIS-017'}
        assert 'tools/test_evidence.py' in q['search_hints']
        assert {'INV-001','RULE-TRANSFER-001'}<=q['related_rules'].keys()
        assert {Path(x).name for x in q['consumers']}=={'tanitim.html','CATALOG.md'}
        assert set(query('VIS-010')['assets'])=={'VIS-010','SUM-014'}
        assert 'VIS-002' in query('INV-001')['assets']
        for area,yes,no in [('wallet','SUM-001','SUM-005'),('qr','SUM-005','SUM-001')]:
            page=(finance/f'areas/{area}.md').read_text()
            assert yes in page and no not in page and 'SUM-009' not in page
        print('Ters tüketici sorgusu ve ayrık alanlar geçti.')
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'a.png'
        g=Path(tmp)/'b.png'
        im=Image.new('RGB',(20,20),'black')
        im.save(f,compress_level=0)
        im.save(g,compress_level=9)
        assert compare(f,g)=='encoding_only'
        im.putpixel((1,1),(1,0,0))
        im.save(g)
        assert compare(f,g)=='changed_pixels=1'
        im.resize((21,20)).save(g)
        assert compare(f,g)=='resized'
    print('Kodlama, tek piksel ve boyut farkı ayrıldı.')


if __name__=='__main__':
    run()
