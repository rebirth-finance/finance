from pathlib import Path
import json, os, re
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
REGISTRY=root/'visuals/ids.json'

# --- Görsel kimlikleri: sabit kayıt, üretim sırasından bağımsız ---
def load_registry(text):
    def no_duplicate_keys(pairs):
        keys=[k for k,_ in pairs]
        if len(keys)!=len(set(keys)): raise ValueError('yinelenen kayıt anahtarı')
        return dict(pairs)
    registry=json.loads(text,object_pairs_hook=no_duplicate_keys)
    ids=list(registry.values())
    if len(ids)!=len(set(ids)): raise ValueError('yinelenen görsel kimliği')
    if not all(re.fullmatch(r'VIS-\d{3}',i) for i in ids): raise ValueError('geçersiz kimlik')
    return registry
def assign(registry,key):
    if key not in registry:  # yeni görsel her zaman en büyük kimliğin bir sonrasını alır, eski kimlik tekrar kullanılmaz
        registry[key]=f"VIS-{max([int(i[4:]) for i in registry.values()] or [0])+1:03d}"
    return registry[key]
def original_key(device,surface,state): return f'RF-0042/{device}/web/{surface}/{state}'
def composition_key(n,state): return f'RF-0042/multi-device/RF-0042-two-device/{n}-{state}'
def validate(assets):
    ids=[a['id'] for a in assets]
    if len(ids)!=len(set(ids)): raise ValueError('yinelenen görsel kimliği')
    by_id={a['id']:a for a in assets}
    for a in assets:
        for s in a.get('sources',[]):
            if s not in by_id or by_id[s]['device']=='multi-device': raise ValueError('eksik kaynak '+s)
STATES=['pending','completed','failed','other']; VIEWS=['wallet','qr']; PAIRS={'desktop':'wallet','mobile':'qr'}; STEPS=['pending','completed']
def build(registry,order):
    assets=[]
    for device,surface,state in order: assets.append(dict(id=assign(registry,original_key(device,surface,state)),device=device,surface=surface,state=state))
    for n,state in enumerate(STEPS,1):
        assets.append(dict(id=assign(registry,composition_key(n,state)),device='multi-device',state=state,sources=[assign(registry,original_key(d,s,state)) for d,s in PAIRS.items()]))
    return assets
def id_selftests():
    base=load_registry(REGISTRY.read_text())
    order=[(d,v,s) for d in ['mobile','desktop'] for s in STATES for v in VIEWS]
    reference={a['id']:a for a in build(dict(base),order)}
    assert len(base)==18 and set(reference)==set(base.values())
    # üretim sırası tersine dönerse ve araya yeni bir görsel girerse eski kimlikler ve kaynak bağlantıları değişmez
    shuffled=list(reversed(order)); shuffled.insert(5,('tablet','wallet','pending'))
    registry=dict(base); assets=build(registry,shuffled); validate(assets)
    assert {k:registry[k] for k in base}==base
    for a in assets:
        if a['id'] in reference: assert a==reference[a['id']],a
    assert registry[original_key('tablet','wallet','pending')]=='VIS-019'
    # yinelenen kimlik, yinelenen anahtar ve eksik kaynak testi düşürmeli
    for bad in ['{"a":"VIS-001","b":"VIS-001"}','{"a":"VIS-001","a":"VIS-002"}','{"a":"X-1"}']:
        try: load_registry(bad)
        except ValueError: pass
        else: raise RuntimeError(bad)
    for bad in [[dict(id='VIS-001',device='mobile'),dict(id='VIS-001',device='desktop')],[dict(id='VIS-017',device='multi-device',sources=['VIS-099'])]]:
        try: validate(bad)
        except ValueError: pass
        else: raise RuntimeError(bad)
    print('ids 18 stable + reorder/insert + 5 negative controls passed')
id_selftests()
registry=load_registry(REGISTRY.read_text())
assets=[]

# --- İşlem detayı prototipi ---
def scope(page):
    assert sorted(page.locator('nav button:visible').evaluate_all('(buttons)=>buttons.map(b=>b.dataset.view)'))==['qr','wallet']
def check(page,expected):
    assert page.locator('output').is_visible()
    assert page.locator('output').inner_text()==expected
    assert ('✓' in page.locator('article').inner_text()) == (expected=='✓ Ödendi')
    assert page.get_by_text('RF-0042').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')

# --- İki cihazlı tanıtım ---
WIDTHS=[1400,1366,1280,1024,390]
LAYOUT='''()=>{
 const w=innerWidth,r=e=>e.getBoundingClientRect(),q=s=>[...document.querySelectorAll(s)];
 const problems=[];
 for(const e of [document.documentElement,document.body]) if(getComputedStyle(e).overflowX==='hidden'||getComputedStyle(e).overflow==='hidden') problems.push('overflow hidden');
 if(document.documentElement.scrollWidth>w) problems.push('yatay kaydırma '+document.documentElement.scrollWidth);
 for(const e of q('header,.tags span,nav button,figure,figure img,figcaption,ol li,footer')){
  const b=r(e); if(b.width<=0||b.height<=0||b.left<-0.5||b.right>w+0.5) problems.push('kesik '+(e.id||e.className||e.tagName));
 }
 for(const i of q('figure img')){const b=r(i); if(Math.abs(b.height-b.width*i.naturalHeight/i.naturalWidth)>2) problems.push('kırpılmış görsel '+i.id)}
 const blocks=q('header,figure.laptop,figure.phone,ol,footer').map(r);
 for(let a=0;a<blocks.length;a++)for(let b=a+1;b<blocks.length;b++){const x=blocks[a],y=blocks[b];
  if(x.left<y.right-0.5&&y.left<x.right-0.5&&x.top<y.bottom-0.5&&y.top<x.bottom-0.5) problems.push('çakışma '+a+'-'+b)}
 return problems}'''
def demo(page,step):
    by_id={a['id']:a for a in assets}
    sources=[]
    for device,surface in PAIRS.items():
        img=page.locator(f'#{device}')
        asset=by_id[img.get_attribute('data-asset')]
        assert (asset['device'],asset['surface'],asset['state'],asset['sample_record'])==(device,surface,step,'RF-0042')
        assert img.get_attribute('src')==asset['file'] and page.locator(f'#{device}-link').get_attribute('href')==asset['file']
        assert img.evaluate('i=>i.decode().then(()=>i.naturalWidth>0,()=>false)') and img.is_visible()
        name={'desktop':'Masaüstü','mobile':'Mobil'}[device]
        assert img.get_attribute('alt')==name+' · '+asset['alt']
        caption=page.locator(f'#{device}-caption')
        assert caption.is_visible() and caption.inner_text()==name+' · '+asset['alt']
        sources.append(asset['id'])
    tags=page.locator('.tags span:visible').all_inner_texts()
    assert tags==['Prototip','Yalnız dahili inceleme','Sentetik veri · Para hareketi yok'],tags
    assert page.locator('#synthetic').is_visible()
    assert page.get_by_text('canlı veri aktarımı yoktur').count()==1
    assert page.locator('nav button[aria-pressed=true]').evaluate_all('bs=>bs.map(b=>b.dataset.step)')==[step]
    assert page.locator('li[aria-current=step]').evaluate_all('ls=>ls.map(l=>l.dataset.step)')==[step]
    problems=page.evaluate(LAYOUT); assert not problems,problems
    return sources
def walk(page,mutation=None,shots=None):
    page.goto((root/'tanitim.html').as_uri())
    if mutation: page.evaluate(mutation)
    for n,step in enumerate(['pending','completed','pending']):
        page.locator(f'nav button[data-step={step}]').click()
        sources=demo(page,step)
        if shots is not None and n<2: shots.append((step,sources,page.screenshot(full_page=True) if capture else None))

with sync_playwright() as engine:
    browser=engine.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    print('browser',browser.version)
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
                if capture: p.screenshot(path=root/path,full_page=True)
                assets.append(dict(id=assign(registry,original_key(device,view,key)),device=device,platform='web',surface=view,scene='RF-0042-'+key,sample_record='RF-0042',state=key,file=path,alt=title+' · '+label))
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
    shots=[]
    for w in WIDTHS:
        p=browser.new_page(viewport=dict(width=w,height=900)); p.set_default_timeout(3000)
        walk(p,shots=shots if w==1400 else None)
        p.close()
    print('demo',len(WIDTHS),'widths x pending→completed→pending via buttons passed')
    for n,(step,sources,png) in enumerate(shots,1):
        path=f'visuals/multi-device/transfer/RF-0042/{n}-{step}.png'
        if capture: (root/path).parent.mkdir(parents=True,exist_ok=True); (root/path).write_bytes(png)
        assets.append(dict(id=assign(registry,composition_key(n,step)),device='multi-device',surface='wallet+qr',scene='RF-0042-two-device',sample_record='RF-0042',step=n,state=step,sources=sources,file=path,alt=f'Adım {n} · Masaüstü cüzdan ve mobil QR · '+{a['id']:a for a in assets}[sources[0]]['alt'].split(' · ')[1]))
    negatives=[(1400,'document.querySelectorAll("nav button").forEach(b=>b.replaceWith(b.cloneNode(true)))'),
               (1400,'document.querySelector("#synthetic").textContent="Senaryo"'),
               (1400,'document.querySelector("#synthetic").remove()'),
               (1400,'document.querySelector("#synthetic").style.display="none"'),
               (1400,'document.querySelector(".tags span").remove()'),
               (1400,'document.querySelector("footer").remove()'),
               (1400,'steps.pending.mobile[1]="visuals/mobile/transfer/qr/completed.png"'),
               (1400,'steps.pending.desktop[0]="VIS-010"'),
               (1400,'document.querySelector("li[data-step=completed]").dataset.step="x"'),
               (390,'document.querySelector(".stage").style.minWidth="1300px"'),
               (390,'document.body.style.overflowX="hidden";document.querySelector(".stage").style.minWidth="1300px"'),
               (1024,'document.querySelector(".phone").style.marginTop="-400px"')]
    for w,mutation in negatives:
        p=browser.new_page(viewport=dict(width=w,height=900)); p.set_default_timeout(3000)
        try: walk(p,mutation)
        except (AssertionError,KeyError,TypeError,BrowserError): pass
        else: raise RuntimeError(mutation)
        p.close()
    print('demo',len(negatives),'negative controls passed')
    browser.close()
validate(assets)
assert len(assets)==len(registry) and {a['id'] for a in assets}==set(registry.values()),'kayıtta karşılığı olmayan görsel'
manifest(REGISTRY,json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
manifest(root/'visuals/index.json',json.dumps(dict(product='Rebirth Finance',revision='T01.2',usage='internal_review',maturity='prototype',platform='web',id_registry='visuals/ids.json',assets=assets),ensure_ascii=False,indent=2))
