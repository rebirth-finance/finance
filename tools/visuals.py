"""Generate in a disposable copy. Never update approvals or original files."""
import argparse
from hashlib import sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import re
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


def source(pid, data):
    path=Path(data.get('code_root',('examples/' if data.get('example') else 'apps/')+pid))
    if path.is_absolute() or not (ROOT/path).resolve().is_relative_to(ROOT) or not (ROOT/path).is_dir() or (ROOT/path).resolve()==ROOT:
        raise SystemExit('Geçersiz ürün kökü: '+str(path))
    return path


def capture(copy, original, data, pid, tmp):
    config=data.get('capture',{})
    jobs=config.get('scripts',['tests/test_'+pid.replace('-','_')+'.py'])
    mode=config.get('mode','directory')
    if not jobs or mode not in {'directory','inplace'}:
        raise SystemExit('Geçersiz capture kaydı')
    images={}
    for r in data['records']:
        if 'asset' not in r:
            continue
        path=(ROOT/r['path']).resolve().relative_to(original.resolve())
        filename=r.get('capture_name',r['device']+'-'+path.name)
        if filename in images or Path(filename).name!=filename:
            raise SystemExit('Benzersiz capture_name gerekli: '+filename)
        images[filename]=path
    if mode=='inplace':
        for image in copy.rglob('*.png'):
            image.unlink()
    for index,job in enumerate(jobs):
        script=(copy/job).resolve()
        if not script.is_relative_to(copy) or script.suffix!='.py' or not script.is_file():
            raise SystemExit('Üretim testi bulunamadı: '+job)
        folder=tmp/('shots-'+str(index))
        cmd=[sys.executable,str(script),'--capture']
        if mode=='directory':
            cmd.append(str(folder))
        subprocess.run(cmd,cwd=copy,check=True)
        if mode=='directory':
            if not folder.is_dir() or not any(folder.rglob('*.png')):
                raise SystemExit('Üretim işi PNG üretmedi: '+job)
            for shot in folder.rglob('*.png'):
                target=copy/images.get(shot.name,Path('visuals')/shot.relative_to(folder))
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(shot,target)
                images.pop(shot.name,None)
    if mode=='directory' and images:
        raise SystemExit('Üretilmeyen sahneler: '+', '.join(images))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('product',nargs='?')
    parser.add_argument('output',type=Path,nargs='?')
    parser.add_argument('--diagnose',action='store_true')
    parser.add_argument('--profile',action='store_true')
    args = parser.parse_args()
    if args.profile:
        env=environment()
        print(json.dumps(env,indent=2))
        if env!=json.loads(PROFILE.read_text()):
            parser.error('Referans profil ile uyuşmuyor')
        return
    if not args.output or not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',args.product or ''):
        parser.error('Ürün kimliği ve yeni çıktı dizini gerekli.')
    data=json.loads((ROOT/'products'/args.product/'catalog.json').read_text())
    original=ROOT/source(args.product,data)
    out=args.output.resolve()
    if out.is_relative_to(ROOT):
        parser.error('Depo dışında yeni bir çıktı dizini kullan.')
    env=environment()
    print(env)
    matches=env==json.loads(PROFILE.read_text())
    if not matches and not args.diagnose:
        parser.error('Üretim profili farklı. Yalnız teşhis için --diagnose kullan.')
    out.mkdir(parents=True,exist_ok=False)
    results={}
    with tempfile.TemporaryDirectory() as tmp:
        copy=Path(tmp)/'repo'/original.relative_to(ROOT)
        shutil.copytree(original,copy)
        capture(copy,original,data,args.product,Path(tmp))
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
