"""P04 B · ozet.html sözleşme testleri. Çalıştırma: python tests/ozet.py (CHROMIUM_PATH isteğe bağlı)."""
from pathlib import Path
import json, os, re
from urllib.parse import urlencode
from playwright.sync_api import sync_playwright, Error as BrowserError
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--capture',action='store_true',help='Yalnız ayrı kopyada görüntüleri ve dizinleri yenile')
capture=parser.parse_args().capture

def manifest(path, text):
    if capture:
        path.write_text(text,encoding='utf8')
    elif json.loads(path.read_text(encoding='utf8')) != json.loads(text):
        raise AssertionError('Görsel kaydı eskimiş: '+str(path))

root=Path(__file__).resolve().parents[1]
SUMMARY=root/'visuals/summary.json'
VIS=json.loads((root/'visuals/ids.json').read_text())
DEVICES=[('mobile',390,844),('desktop',1366,840)]
# Bağımsız beklentiler: sözleşme metninden, uygulamadan değil.
SOURCE={'wallet':'Cüzdan','qr':'QR ödeme'}
STATUS={'pending':'Bekliyor','completed':'Ödendi','failed':'Başarısız'}
UNKNOWN='Durum doğrulanamadı'
LABELS={'#prototype':'Prototip','#synthetic':'Sentetik veri','#no-money':'Para hareketi yok'}
VALID=[(view,state) for view in SOURCE for state in ['pending','completed','failed','refunded','Completed','__proto__','constructor']]
INVALID={
 'no-query':'',
 'missing-id':'state=completed&view=qr','missing-state':'id=RF-0042&view=qr','missing-view':'id=RF-0042&state=completed',
 'duplicate-id':'id=RF-0042&id=RF-0042&state=completed&view=qr','duplicate-state':'id=RF-0042&state=completed&state=completed&view=qr',
 'duplicate-view':'id=RF-0042&state=completed&view=qr&view=qr','conflicting-state':'id=RF-0042&state=pending&state=completed&view=wallet',
 'empty-id':'id=&state=completed&view=qr','empty-state':'id=RF-0042&state=&view=qr','empty-view':'id=RF-0042&state=completed&view=',
 'other-id':'id=RF-0043&state=completed&view=qr','lowercase-id':'id=rf-0042&state=completed&view=qr','spaced-id':'id=RF-0042%20&state=completed&view=qr',
 'invalid-view':'id=RF-0042&state=completed&view=card','uppercase-view':'id=RF-0042&state=completed&view=QR','proto-view':'id=RF-0042&state=completed&view=__proto__',
}
FORBIDDEN=re.compile(r'dekont|makbuz|onaylandı|kanıtlandı|garanti',re.I)

def prototype_values(page,view):
    page.goto((root/'index.html').as_uri())
    page.locator(f'[data-view="{view}"]').click()
    dd=lambda t:page.locator('dl div',has_text=t).locator('dd').inner_text()
    return dict(amount=page.locator('h2').inner_text(),recipient=dd('Alıcı'),time=dd('İşlem zamanı'),record=dd('İşlem no'),origin=page.locator('#origin').inner_text())
def common(page):
    for selector,text in LABELS.items():
        e=page.locator(selector); assert e.is_visible() and e.inner_text()==text,(selector,e.inner_text() if e.count() else None)
    assert page.locator('#record').is_visible() and page.locator('#record').inner_text()=='RF-0042'
    assert page.get_by_text('ödeme kanıtı değildir').is_visible()
    assert not FORBIDDEN.search(page.locator('body').inner_text())
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert page.evaluate('getComputedStyle(document.body).overflowX!=="hidden"&&getComputedStyle(document.documentElement).overflowX!=="hidden"')
    bad=page.evaluate('[...document.querySelectorAll(".tags span,#source,#record,#status,#amount,dd,dt,#problem,.note")].filter(e=>e.offsetParent).filter(e=>{const b=e.getBoundingClientRect();return b.left<-0.5||b.right>innerWidth+0.5||b.width<=0}).map(e=>e.id||e.tagName)')
    assert not bad,bad
def check_valid(page,view,state,proto):
    common(page)
    assert page.locator('#summary').get_attribute('data-valid')=='true'
    assert page.locator('#source').inner_text()==SOURCE[view]
    assert proto['origin'].startswith(SOURCE[view]+' · ')  # prototip kaynağıyla aynı ad
    assert page.locator('#status').inner_text()==STATUS.get(state,UNKNOWN)
    assert page.locator('#mark').is_visible()==(state=='completed')
    assert page.locator('#amount').inner_text()==proto['amount']
    assert page.locator('#recipient').inner_text()==proto['recipient']
    assert page.locator('#time').inner_text()==proto['time']
    assert page.locator('#record').inner_text()==proto['record']
    assert not page.locator('#problem').is_visible()
def check_invalid(page):
    common(page)
    assert page.locator('#summary').get_attribute('data-valid')=='false'
    assert page.locator('#status').inner_text()==UNKNOWN
    assert not page.locator('#mark').is_visible()
    assert '✓' not in page.locator('body').inner_text() and 'Ödendi' not in page.locator('body').inner_text()
    assert page.locator('#source').inner_text() not in SOURCE.values()
    assert not page.locator('#amount').is_visible()
    assert page.locator('#problem').is_visible() and page.locator('#problem').inner_text().startswith('Bağlantı doğrulanamadı')
def url(query): return (root/'ozet.html').as_uri()+('?'+query if query else '')

# Kimlik kaydı: SUM-xxx, üretim sırasından bağımsız; mevcut VIS kayıtlarına dokunmaz.
def load_registry():
    if not SUMMARY.exists(): return {}
    ids=json.loads(SUMMARY.read_text())['ids']
    assert len(set(ids.values()))==len(ids),'yinelenen özet kimliği'
    return ids
def assign(registry,key):
    if key not in registry: registry[key]=f"SUM-{max([int(i[4:]) for i in registry.values()] or [0])+1:03d}"
    return registry[key]

registry=load_registry(); assets=[]; counts=dict(valid=0,invalid=0,negative=0)
with sync_playwright() as engine:
    browser=engine.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    print('browser',browser.version)
    for device,w,h in DEVICES:
        page=browser.new_page(viewport=dict(width=w,height=h)); page.set_default_timeout(3000)
        proto={view:prototype_values(page,view) for view in SOURCE}
        for view,state in VALID:
            query=urlencode(dict(id='RF-0042',state=state,view=view))
            page.goto(url(query)); check_valid(page,view,state,proto[view]); counts['valid']+=1
            shot={'pending':'pending','completed':'completed','failed':'failed','refunded':'other'}.get(state)
            if shot:
                path=f'visuals/{device}/summary/{view}/{shot}.png'
                if capture: (root/path).parent.mkdir(parents=True,exist_ok=True); page.screenshot(path=root/path,full_page=True)
                assets.append(dict(id=assign(registry,f'RF-0042/{device}/web/summary/{view}/{shot}'),device=device,platform='web',surface='summary',view=view,state=shot,sample_record='RF-0042',query='?'+query,
                    sources=[VIS[f'RF-0042/{device}/web/{view}/{shot}']],file=path,alt=f'İşlem özeti · {SOURCE[view]} · {STATUS.get(state,UNKNOWN)}'))
        for name,query in INVALID.items():
            page.goto(url(query)); check_invalid(page); counts['invalid']+=1
            if name=='other-id':
                path=f'visuals/{device}/summary/invalid/other-id.png'
                if capture: (root/path).parent.mkdir(parents=True,exist_ok=True); page.screenshot(path=root/path,full_page=True)
                assets.append(dict(id=assign(registry,f'RF-0042/{device}/web/summary/invalid/other-id'),device=device,platform='web',surface='summary',view=None,state='invalid',sample_record='RF-0042',query='?'+query,
                    sources=[],file=path,alt='İşlem özeti · Bağlantı doğrulanamadı · '+UNKNOWN))
        # Negatif kontroller: testin bu hataları yakaladığını kanıtlar.
        rendered=[('id=RF-0042&state=pending&view=qr','valid','document.getElementById("mark").hidden=false'),
                  ('id=RF-0042&state=completed&view=qr','valid','document.getElementById("source").textContent="QR"'),
                  ('id=RF-0042&state=completed&view=wallet','valid','document.getElementById("amount").textContent="₺1.520,00"'),
                  ('id=RF-0042&state=completed&view=wallet','valid','document.getElementById("time").textContent="20 Ara 2026 · 14.32"'),
                  ('id=RF-0042&state=failed&view=qr','valid','document.getElementById("status").textContent="× Başarısız"'),
                  ('id=RF-0042&state=pending&view=qr','valid','document.getElementById("no-money").remove()'),
                  ('id=RF-0042&state=pending&view=qr','valid','document.getElementById("prototype").style.visibility="hidden"'),
                  ('id=RF-0042&state=pending&view=qr','valid','document.getElementById("synthetic").textContent="Örnek"'),
                  ('id=RF-0042&state=pending&view=qr','valid','document.querySelector(".note").textContent="Ödeme dekontu"'),
                  ('id=RF-0043&state=completed&view=qr','invalid','document.getElementById("status").textContent="Ödendi"'),
                  ('id=RF-0043&state=completed&view=qr','invalid','document.getElementById("details").hidden=false'),
                  ('id=RF-0042&state=completed&view=qr','valid','document.querySelector("main").style.minWidth="1500px"')]
        for query,kind,mutation in rendered:
            page.goto(url(query)); page.evaluate(mutation)
            values=dict(p.split('=') for p in query.split('&'))
            try: check_valid(page,values['view'],values['state'],proto[values['view']]) if kind=='valid' else check_invalid(page)
            except (AssertionError,BrowserError): counts['negative']+=1
            else: raise RuntimeError(mutation)
        # Ayrıştırıcı gevşetilirse geçersiz girdiler başarı göstermeli ve test düşmeli.
        for init,query in [('URLSearchParams.prototype.getAll=function(k){const v=this.get(k);return v===null?[]:[v]}','id=RF-0042&state=pending&state=completed&view=wallet'),
                           ('const _g=URLSearchParams.prototype.getAll;URLSearchParams.prototype.getAll=function(k){return k==="id"?["RF-0042"]:_g.call(this,k)}','id=RF-0043&state=completed&view=qr')]:
            p=browser.new_page(viewport=dict(width=w,height=h)); p.set_default_timeout(3000); p.add_init_script(init)
            p.goto(url(query))
            try: check_invalid(p)
            except (AssertionError,BrowserError): counts['negative']+=1
            else: raise RuntimeError(init)
            p.close()
        print(device,f'{len(VALID)} valid + {len(INVALID)} invalid + 14 negative controls passed')
    browser.close()
assert counts==dict(valid=2*len(VALID),invalid=2*len(INVALID),negative=28),counts
assert len({a['id'] for a in assets})==len(assets)==18
for a in assets:
    for s in a['sources']: assert s in VIS.values(),'eksik kaynak '+s
manifest(SUMMARY,json.dumps(dict(product='Rebirth Finance',revision='P04-B',usage='internal_review',maturity='prototype',platform='web',contract='ozet.html?id=RF-0042&state=<durum>&view=wallet|qr',
    note='Kaynaklar visuals/ids.json içindeki VIS kimlikleridir; bu dosya onları değiştirmez.',ids=registry,assets=assets),ensure_ascii=False,indent=2)+'\n')
print('summary',len(assets),'images, registry',len(registry))
