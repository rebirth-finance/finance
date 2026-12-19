from pathlib import Path
import json, os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
assets=[]
def scope(page):
    assert sorted(page.locator('nav button:visible').evaluate_all('(buttons)=>buttons.map(b=>b.dataset.view)'))==['qr','wallet']
def check(page,expected):
    assert page.locator('output').is_visible()
    assert page.locator('output').inner_text()==expected
    assert ('✓' in page.locator('article').inner_text()) == (expected=='✓ Ödendi')
    assert page.get_by_text('RF-0042').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
with sync_playwright() as engine:
    browser=engine.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    for device,w,h in [('mobile',390,844),('desktop',1366,840)]:
        p=browser.new_page(viewport=dict(width=w,height=h))
        p.goto((root/'index.html').as_uri())
        scope(p)
        for key,label in [('pending','◷ Bekliyor'),('completed','✓ Ödendi'),('failed','× Başarısız'),('other','? Durum doğrulanamadı')]:
            p.locator(f'[data-code="{key}"]').click()
            for view,title in [('wallet','Cüzdan hareketi'),('qr','QR ödeme sonucu')]:
                p.locator(f'[data-view="{view}"]').click()
                assert p.locator('h3').inner_text()==title
                check(p,label)
                path=f'visuals/{device}/transfer/{view}/{key}.png'
                p.screenshot(path=root/path,full_page=True)
                assets.append(dict(id=f'VIS-{len(assets)+1:03d}',device=device,platform='web',surface=view,scene='RF-0042-'+key,sample_record='RF-0042',state=key,file=path,alt=title+' · '+label))
        p.reload()
        for mutation in ['document.querySelector("[data-view=qr]").remove()','document.querySelector("nav").remove()','document.querySelector("output").textContent="✓ Ödendi"']:
            p.evaluate(mutation)
            try:
                scope(p)
                check(p,'◷ Bekliyor')
            except AssertionError: pass
            else: raise RuntimeError(mutation)
            p.reload()
            scope(p)
            check(p,'◷ Bekliyor')
        print(device,'8 states + 3 negative controls passed')
    by_id={a['id']:a for a in assets}
    pairs={'desktop':'wallet','mobile':'qr'}
    def demo(page,step):
        sources=[]
        for device,surface in pairs.items():
            img=page.locator(f'#{device}')
            asset=by_id[img.get_attribute('data-asset')]
            assert (asset['device'],asset['surface'],asset['state'],asset['sample_record'])==(device,surface,step,'RF-0042')
            assert img.get_attribute('src')==asset['file'] and img.get_attribute('alt').endswith(asset['alt'])
            assert img.evaluate('i=>i.complete&&i.naturalWidth>0') and img.is_visible()
            sources.append(asset['id'])
        assert page.locator('.tags').inner_text().split('\n')[:2]==['Prototip','Yalnız dahili inceleme']
        assert page.get_by_text('canlı veri aktarımı yoktur').count()==1
        assert page.evaluate('Math.max(...[...document.querySelectorAll("figure")].map(f=>f.getBoundingClientRect().bottom)) <= document.querySelector("ol").getBoundingClientRect().top')
        assert page.locator('li[aria-current=step]').get_attribute('data-step')==step
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        return sources
    p=browser.new_page(viewport=dict(width=1400,height=900))
    for n,step in enumerate(['pending','completed'],1):
        p.goto((root/'tanitim.html').as_uri()+'?adim='+step)
        sources=demo(p,step)
        path=f'visuals/multi-device/transfer/RF-0042/{n}-{step}.png'
        (root/path).parent.mkdir(parents=True,exist_ok=True)
        p.screenshot(path=root/path,full_page=True)
        assets.append(dict(id=f'VIS-{len(assets)+1:03d}',device='multi-device',surface='wallet+qr',scene='RF-0042-two-device',sample_record='RF-0042',step=n,state=step,sources=sources,file=path,alt=f'Adım {n} · Masaüstü cüzdan ve mobil QR · '+by_id[sources[0]]['alt'].split(' · ')[1]))
    for mutation in ['document.querySelector("#mobile").src="visuals/mobile/transfer/qr/completed.png"','document.querySelector("#desktop").dataset.asset="VIS-010"','document.querySelector(".tags span").remove()','document.querySelector("footer").remove()']:
        p.goto((root/'tanitim.html').as_uri()+'?adim=pending')
        p.evaluate(mutation)
        try: demo(p,'pending')
        except (AssertionError,KeyError): pass
        else: raise RuntimeError(mutation)
    print('multi-device 2 steps + 4 negative controls passed')
    browser.close()
(root/'visuals/index.json').write_text(json.dumps(dict(product='Rebirth Finance',revision='T01.2',usage='internal_review',maturity='prototype',platform='web',assets=assets),ensure_ascii=False,indent=2))
