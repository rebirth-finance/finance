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
                assets.append(dict(device=device,scene='RF-0042-'+key,surface=view,file=path,alt=title+' · '+label))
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
    browser.close()
(root/'visuals/index.json').write_text(json.dumps(dict(product='Rebirth Finance',revision='T01.1',usage='internal_review',maturity='prototype',platform='web',assets=assets),ensure_ascii=False,indent=2))
