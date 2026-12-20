"""Generate in a disposable copy. Never update approvals or original files."""
import argparse
from hashlib import sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / 'tools/render-profile.json'


def environment():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        page = browser.new_page()
        canvas = page.evaluate("""() => {
            const c=document.createElement('canvas'); c.width=680;c.height=260;
            const g=c.getContext('2d');
            ['Arial','system-ui','Georgia','sans-serif'].forEach((f,i)=>{
                for (const bold of [0,1]) {
                    g.font=(bold?'bold ':'')+'20px '+f;
                    g.fillText('İışğçöü ₺ 1.250,00 ◷ ✓ × ABC xyz 0123456789',5,24+60*i+bold*26);
                }
            });
            return c.toDataURL()
        }""")
        result = dict(os=platform.system(), arch=platform.machine(), chromium=browser.version,
                      playwright=version('playwright'), font_probe=sha256(canvas.encode()).hexdigest(),
                      locale=page.evaluate('navigator.language'), dpr=page.evaluate('devicePixelRatio'))
        browser.close()
        return result


def compare(old, new, diff=None):
    from PIL import Image, ImageChops
    if not old.is_file() or not new.is_file():
        return 'missing'
    if old.read_bytes() == new.read_bytes():
        return 'identical'
    with Image.open(old) as a, Image.open(new) as b:
        if a.size != b.size:
            return 'resized'
        delta = ImageChops.difference(a.convert('RGBA'), b.convert('RGBA'))
        mask = delta.getchannel(0)
        for band in delta.split()[1:]:
            mask = ImageChops.lighter(mask, band)
        if not mask.getbbox():
            return 'encoding_only'
        if diff:
            diff.parent.mkdir(parents=True, exist_ok=True)
            mask.point(lambda x: 255 if x else 0).save(diff)
        return 'changed_pixels=' + str(mask.width * mask.height - mask.histogram()[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('product', choices=['sergi','rebirth-finance'])
    parser.add_argument('output',type=Path)
    parser.add_argument('--diagnose',action='store_true')
    args = parser.parse_args()
    out=args.output.resolve()
    if out.is_relative_to(ROOT):
        parser.error('Depo dışında yeni bir çıktı dizini kullan.')
    env=environment()
    print(env)
    matches=env==json.loads(PROFILE.read_text())
    if not matches and not args.diagnose:
        parser.error('Üretim profili farklı. Yalnız teşhis için --diagnose kullan.')
    out.mkdir(parents=True,exist_ok=False)
    original=ROOT/'examples'/args.product
    jobs=['test_guide'] if args.product=='sergi' else ['check','ozet']
    results={}
    with tempfile.TemporaryDirectory() as tmp:
        copy=Path(tmp)/args.product
        shutil.copytree(original,copy)
        for job in jobs:
            # Never compare an unmodified copy if a capture is accidentally skipped.
            if job=='test_guide':
                for img in copy.glob('*.png'):
                    img.unlink()
            elif job=='check':
                for img in (copy/'visuals').rglob('*.png'):
                    if 'summary' not in img.parts:
                        img.unlink()
            else:
                for img in (copy/'visuals').rglob('*.png'):
                    if 'summary' in img.parts:
                        img.unlink()
            subprocess.run([sys.executable,'tests/'+job+'.py','--capture'],cwd=copy,check=True)
        if args.product=='sergi':
            subprocess.run([sys.executable,'tests/test_guide.py'],cwd=copy,check=True)
        names={p.relative_to(d) for d in [copy,original] for p in d.rglob('*.png')}
        if not names:
            raise SystemExit('Görsel yok')
        for name in sorted(names):
            results[str(name)]=compare(original/name,copy/name,out/'diff'/name)
        for p in copy.rglob('*.json'):
            name=p.relative_to(copy)
            if not (original/name).exists() or json.loads(p.read_text())!=json.loads((original/name).read_text()):
                results[str(name)]='manifest_changed'
        shutil.copytree(copy,out/'candidate')
    report=dict(profile=env,profile_match=matches,files=results)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(len(results),'kayıt',out/'report.json')
    if not matches or any(s not in ('identical','encoding_only') for s in results.values()):
        raise SystemExit('Görsel incelemesi gerekiyor')


if __name__ == '__main__':
    main()
