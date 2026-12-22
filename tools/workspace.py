"""Build and verify GitHub navigation. Python 3.10+, no external packages."""
from pathlib import Path
from urllib.parse import quote, unquote
import json, re, sys, os
from hashlib import sha256
sys.dont_write_bytecode = True
from impact import impact, inherited_areas
from evidence import verify_media, check_rules, delivery_requirements
problems = []
review = {}


ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
D = {
    'product': ('Ürünler ve kapsam','Kimin hangi ihtiyacı karşılanıyor? Adayları, örnekleri ve onaylı kapsamı ayır.'),
    'research': ('Ar-Ge','Soruyu, kaynağı, tarihi ve belirsizliği kaydet. İç deneyleri müşteri araştırması olarak sunma.'),
    'design': ('Tasarım','Akışları, durumları ve düzenlenebilir kaynakları bul. Gerçek kullanım boyutunda denetle.'),
    'engineering': ('Mühendislik','Sözleşmeleri, kaynak kodu ve ortak bağımlılıkları incele. Değişiklikten etkilenen tüketicileri belirle.'),
    'visuals': ('Görsel kütüphane','Cihaz, sahne ve kaynak ilişkisini kontrol et. Kullanım iznini asıl kayıttan doğrula.'),
    'marketing': ('Pazarlama','Bir vaadi doğru sürüm ve izinli sahneyle eşleştir. Dahili tanıtımı yayın onayı sayma.'),
    'decisions': ('Kararlar','Kapsam, yürürlük, gerekçe, istisna ve yerine geçtiği kararı birlikte oku.'),
    'business-rules': ('İş kuralları','Hangi koşulda hangi davranış beklenir? Kapsamı ve istisnaları incele.'),
    'invariants': ('System Invariants · Sistem değişmezleri','Hangi koşul tüm ilgili görünümlerde korunmalı? Ortak sınırları ve testleri bul.'),
    'roadmap': ('Yol haritası','Sıradaki sonucu, bağımlılıkları ve kabul ölçütünü bul. Öneriyi taahhüt sayma.'),
    'status': ('Güncel durum','Son doğrulanmış sürümü, devam eden işi, engeli ve sıradaki adımı bul.'),
    'quality': ('Kalite ve denetim','Testleri, olumsuz örnekleri ve açık riskleri birlikte değerlendir.'),
}
DEV = {'desktop':'Masaüstü','mobile':'Mobil','tablet':'Tablet','multi-device':'Çoklu cihaz','none':'Cihazdan bağımsız'}
pages = {}
marker = '<!-- workspace.py generated -->'
def require(ok, msg):
    if not ok: raise ValueError(msg)
def slug(s):
    require(re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', s),s)
    return s
def read(path):
    return json.loads(Path(path).read_text(encoding='utf8'))
def link(page, label, target):
    dest = Path(target).resolve()
    require(dest.is_relative_to(ROOT), target)
    return '[' + label.replace('|',' / ') + '](' + quote(os.path.relpath(dest, Path(page).parent)) + ')'
def row(*items):
    return '| ' + ' | '.join(items) + ' |'
def table(*cols):
    return [row(*cols), row(*(['---']*len(cols)))]
def lines(page, header, body):
    nav = [link(page,t,p) for t,p in [('Başlangıç','README.md'),('Ürünler','products/README.md'),('Disiplinler','disciplines/README.md'),('Durum','workspace/STATUS.md'),('Kılavuz','workspace/GUIDE.md')] if p!=page]
    version=sha256('\n'.join(body).encode()).hexdigest()[:12]
    body=body+['',f'Görünüm sürümü · {version}']
    pages[page] = '\n'.join([marker,'# '+header,'',' · '.join(nav),'',*body,''])
def project(pid): return f'products/{pid}/README.md'
def area(pid,a): return f'products/{pid}/areas/{a}.md'
def discipline(d): return f'disciplines/{d}/README.md'
def read_catalog(file):
    pid=slug(file.parent.name)
    data=read(file)
    for key in ['name','stage','purpose','areas']: require(data[key],str(file))
    for a in data['areas']: slug(a)
    records=data['records']
    # Reuse surface bindings while keeping legacy per-manifest records valid.
    defaults = data.get('manifest_defaults', {})
    require(isinstance(defaults, dict) and set(defaults) <= {'root', 'map', 'inputs'}, 'manifest_defaults')
    manifests = [{**defaults, **entry} for entry in data.get('manifests', [])]
    for manifest in manifests:
        source=read(manifest['path'])
        registry=source.get('ids',{})
        if 'id_registry' in source:
            registry=read(Path(manifest['root'])/source['id_registry'])
        keys={v:k for k,v in registry.items()}
        for item in source['assets']:
            meta={k:v for k,v in item.items() if k!='status'}
            meta.update(revision=source['revision'],identity=keys.get(item['id']),maturity=source['maturity'])
            records.append(dict(title=item['alt'], path=str(Path(manifest['root'])/item['file']),
                areas=manifest['map'][item['surface']], disciplines=['visuals'],
                asset=item['id'], device=item['device'], usage=item.get('usage',source['usage']),
                status=item.get('status','current'), metadata=meta,
                inputs=manifest.get('inputs',{}).get(item['surface'],[]),
                sources=item.get('sources',[])))
    rule_ids=set()
    ids={}
    for r in records:
        path=Path(r['path'])
        require(path.exists() and not path.is_absolute() and '..' not in path.parts, str(path))
        if r['areas']==['*']: r['areas']=list(data['areas'])
        require(r['areas'] and set(r['areas'])<=data['areas'].keys(),r)
        require(r['disciplines'] and set(r['disciplines'])<=D.keys(),r)
        kinds=set(r['disciplines']) & {'business-rules','invariants'}
        if kinds or 'rule_id' in r:
            rid=r.get('rule_id','')
            prefix='INV-' if 'invariants' in kinds else 'RULE-'
            require(len(kinds)==1 and re.fullmatch(prefix+r'[A-Z0-9]+(-[A-Z0-9]+)*',rid),r)
            require(rid not in rule_ids and path.is_file(),rid)
            rule_ids.add(rid)
            tests=r.get('tests',[])
            require(isinstance(tests,list),rid)
            for test in tests:
                require(not Path(test).is_absolute() and Path(test).resolve().is_relative_to(ROOT) and Path(test).is_file(), test)
        if 'asset' in r:
            require(path.is_file() and isinstance(r.get('sources'),list),r)
            require(r['asset'] not in ids and r['device'] in DEV and r['usage'] and 'visuals' in r['disciplines'],r)
            ids[r['asset']]=r
    for manifest in manifests:
        source=read(manifest['path'])
        registry=source.get('ids')
        if 'id_registry' in source:
            registry=read(Path(manifest['root'])/source['id_registry'])
        if registry is not None:
            require(len(registry)==len(source['assets']) and set(registry.values())=={x['id'] for x in source['assets']},'Kimlik dizini uyuşmuyor')
    for k,r in ids.items():
        require(set(r['sources'])<=ids.keys() and k not in r['sources'],k)
    check_rules(file.parent,records)
    delivery_requirements(data,pid)
    problems.extend(verify_media(file.parent,ids,data.get('stale',[]),review.get(pid,[])))
    for r in records:
        for key in r.get('uses',[]):
            require(key in ids, key)
            if ids[key].get('blocked'):
                r['blocked']=True
                problems.append(r['path']+' ← '+key)
    inherited_areas(ids)
    data['ids']=ids
    return pid,data
def use(r):
    return '**İNCELE · Kullanıma kapalı**' if r.get('blocked') else r['usage']
def ref(page,r):
    key=r.get('asset') or r.get('rule_id')
    if r.get('blocked') and 'asset' not in r:
        return '**İNCELE · '+r['title']+'**'
    return link(page,(key+' · ' if key else '')+r['title'],r['path'])
def list_table(page,items):
    if not items: return ['Henüz kayıt yok.']
    rules=all('rule_id' in r for _,r in items)
    out=table('Proje ve alan','Kaynak', *(['Bağlı otomatik testler'] if rules else []))
    for pid,r in items:
        data=projects[pid]
        field=' · '.join(link(page,data['areas'][a],area(pid,a)) for a in r['areas'])
        cells=[link(page,data['name'],project(pid))+' / '+field,ref(page,r)]
        if rules:
            cells.append(' · '.join(link(page,Path(t).name,t) for t in r.get('tests',[])) or '**Test kaydı yok**')
        out.append(row(*cells))
    return out
def build():
    for page in ['README.md','products/README.md']:
        body=['**Üründen başla** ve karar, tasarım, kod, görsel ve testleri birlikte gör. **Disiplinden başla** ve farklı ürünlerin aynı türdeki kaynaklarını karşılaştır.','',
              '## Ürün bazında','']
        body[:0]=['**v1.5 · Günlük çalışma** · '+ ' · '.join(link(page,t,p) for t,p in [
            ('Ajan ilkeleri','AGENTS.md'),('Risk ve teslim','workspace/GUIDE.md'),
            ('Yeni ürün','docs/_template/README.md'),('Son denetim','workspace/AUDIT.md')]),'']
        for example,heading in [(False,'Projeler'),(True,'Örnek arşivi')]:
            group=[(k,v) for k,v in projects.items() if bool(v.get('example'))==example]
            if example and not group: continue
            body += ['### '+heading,'']
            if not group:
                body+=['Örnek dışındaki projeler buraya eklenir. '+link(page,'Yeni proje ekleme','workspace/GUIDE.md'),'']
                continue
            body+=table('Proje','Kapsam','Ürün alanları')
            for k,v in group:
                body.append(row(link(page,v['name'],project(k)),v['stage'],' · '.join(link(page,n,area(k,a)) for a,n in v['areas'].items())))
            body+=['']
        shortcuts = [link(page,title,f'disciplines/visuals/{dev}.md') for dev,title in DEV.items()
                     if any(r.get('device')==dev for v in projects.values() for r in v['records'])]
        if shortcuts: body+=['**Görseller** · '+' · '.join(shortcuts),'']
        body+=['## Disiplin bazında','',*table('Disiplin','Ne bulabilirim?')]
        for d,(t,desc) in D.items(): body.append(row(link(page,t,discipline(d)),desc))
        body+=['','## Başvuru belgeleri','', ' · '.join(link(page,t,p) for t,p in [
            ('Problem','docs/01_problem_nedir.md'),('Çözüm','docs/02_cozum_nedir.md'),
            ('Mimari','docs/03_calisma_ortami_mimarisi.md'),('Tek prompt','docs/04_tek_promptla_x_yapma.md'),
            ('Üç kural','docs/05_vibe_coding_3_kural.md'),('Kayıt örnekleri','workspace/RECORDS.md')]),
            '', ' · '.join(link(page,t,p) for t,p in [('Değişmez başlangıç v1.0','docs/v1.0/01_problem_nedir.md'),
            ('Deney protokolü','docs/experiments.md')])]
        lines(page,'Ürün çalışma alanı' if page=='README.md' else 'Ürün dizini',body)
    page='disciplines/README.md'
    lines(page,'Disiplinler',[*table('Alan','Kayıt anahtarı','Kullanım'),*[row(link(page,t,discipline(d)),d,desc) for d,(t,desc) in D.items()]])
    for pid,v in projects.items():
        for a in [None,*v['areas']]:
            page=area(pid,a) if a else project(pid)
            body=[v['stage']+' · '+v['purpose'],'',link(page,v['name'],project(pid))+' / '+' · '.join(link(page,n,area(pid,b)) if b!=a else '**'+n+'**' for b,n in v['areas'].items()),'']
            items=[r for r in v['records'] if not a or a in r['areas']]
            body+=table('Disiplin','İlgili kaynaklar')
            for d,(t,_) in D.items():
                refs=[ref(page,r) for r in items if d in r['disciplines'] and 'asset' not in r]
                if d=='visuals':
                    for dev,label in DEV.items():
                        n=sum(r.get('device')==dev for r in items)
                        if n: refs.append(link(page,f'{label} ({n})',f'disciplines/visuals/{dev}.md'))
                body.append(row(link(page,t,discipline(d)),' · '.join(refs) or 'Kayıt yok'))
            for dev,title in DEV.items():
                media=[r for r in items if r.get('device')==dev]
                if media: body+=['','### '+title,'',*table('Görsel','Kullanım','Kaynaklar')]
                for r in media: body.append(row(ref(page,r),use(r),' · '.join(link(page,k,v['ids'][k]['path']) for k in r['sources']) or '—'))
            lines(page,v['areas'][a] if a else v['name'],body)
    for d,(title,desc) in D.items():
        page=discipline(d)
        items=[(k,r) for k,v in projects.items() for r in v['records'] if d in r['disciplines']]
        body=[desc,'',link(page,'Kayıt ve kabul ölçütleri','workspace/RECORDS.md'),'']
        if d in ('business-rules','invariants'):
            other='business-rules' if d=='invariants' else 'invariants'
            body += [link(page,D[other][0],discipline(other))+' · '+link(page,'Kalite ve denetim',discipline('quality')),'',
                     'Test bağlantıları kayıtlı kontrolleri gösterir. Son çalışma sonucunu ilgili deney kaydından doğrula.','']
        if d=='quality':
            body += [link(page,'Çalışma alanı testi','tools/test_workspace.py'),'']
        if d in ['quality','status','roadmap','decisions','research']:
            body+=[link(page,'Çalışma ortamı · Karar, deneyler ve açık işler','workspace/STATUS.md'),'']
        if d=='visuals':
            body+=table('Cihaz','Görsel sayısı')
            for dev,label in DEV.items():
                subset=[(k,r) for k,r in items if r.get('device')==dev]
                target=f'disciplines/visuals/{dev}.md'
                body.append(row(link(page,label,target) if subset else label,str(len(subset))))
                if subset:
                    gallery=['Ayrıntı için görüntüyü aç. Kullanım izni ürün kaydından gelir.','',*table('Ön izleme','Proje ve görsel','Kullanım · Bağlı asıllar')]
                    for k,r in subset:
                        v=projects[k]
                        gallery.append(row(('' if r.get('blocked') else '!')+link(target,r['title'],r['path']),link(target,v['name'],project(k))+' · '+ref(target,r),use(r)+' '+' '.join(link(target,i,v['ids'][i]['path']) for i in r['sources'])))
                    lines(target,label+' · Görseller',gallery)
            body+=['']
        for ex,title2 in [(False,'Projeler'),(True,'Örnekler')]:
            body+=['## '+title2,'',*list_table(page,[(k,r) for k,r in items if bool(projects[k].get('example'))==ex and 'asset' not in r]),'']
        if d in ('business-rules','invariants'): body.pop()
        lines(page,title,body)
def check():
    if problems:
        raise ValueError('Görsel incelemesi gerekli\n'+'\n'.join(problems))
    for page,content in pages.items():
        require(Path(page).is_file() and Path(page).read_text(encoding='utf8')==content,'Güncel değil: '+page)
    count=0
    for md in Path('.').rglob('*.md'):
        s=md.read_text(encoding='utf8')
        require(not s.startswith(marker) or str(md) in pages, 'Eski dizin: '+str(md))
        for url in re.findall(r'\]\(([^)]+)\)', s):
            if url.startswith(('https://','http://','#')): continue
            dest=(md.parent/unquote(url.split('#')[0])).resolve()
            require(dest.is_relative_to(ROOT) and dest.exists(),f'{md} → {url}')
            count+=1
    print(len(pages),'sayfa,',count,'yerel bağlantı ve görsel,',len(projects),'proje')
if __name__=='__main__':
    if len(sys.argv)==4 and sys.argv[1]=='impact':
        pid=slug(sys.argv[2])
        path=Path('products')/pid/'catalog.json'
        require(path.is_file(),pid)
        print(json.dumps(impact(pid,read_catalog(path)[1],sys.argv[3]),ensure_ascii=False,indent=2))
        sys.exit(1 if problems else 0)
    if len(sys.argv) in (4,5) and sys.argv[1]=='new':
        if len(sys.argv)==5 and sys.argv[4]!='--example':
            sys.exit('Yalnız --example seçeneği destekleniyor')
        path=Path('products')/slug(sys.argv[2])
        path.mkdir(parents=True,exist_ok=False)
        data=dict(name=sys.argv[3],stage='Taslak',purpose='Amaç henüz kaydedilmedi.',areas={'general':'Genel'},records=[])
        data['example']=len(sys.argv)==5
        data['code_root']=('examples/' if data['example'] else 'apps/')+path.name
        brief=path/'START.md'
        brief.write_text('# '+data['name']+' · Başlangıç\n\n'
            'Taslak · Standart v1.5 · [Kaynak soruları](../../docs/_template/README.md)\n\n'
            '- Kullanıcı, ihtiyaç ve gözlenebilir sonuç henüz kaydedilmedi.\n'
            '- Ortak veri, eşzamanlı işlem ve belirsiz sonucu incele.\n'
            '- Kural · RULE-… · koşul, sonuç, istisna ve kapsam.\n'
            '- Test · başlangıç verisi, eylem, beklenen sonuç, ret sonrası kayıt ve kanıt.\n'
            '- Kod kökü · `'+data['code_root']+'`\n'
            '- Teslimde bu taslağı gerçek kaynaklara bağla veya kaldır.\n',encoding='utf8')
        data['records'].append(dict(title='Başlangıç ve kapsam',path=str(brief),areas=['*'],disciplines=['product']))
        (path/'catalog.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    elif len(sys.argv)>=4 and sys.argv[1]=='review':
        pid=slug(sys.argv[2])
        require((Path('products')/pid/'catalog.json').is_file(),pid)
        review[pid]=sys.argv[3:]
    elif sys.argv[1:] not in [['check'],['build']]:
        sys.exit('workspace.py build | check | impact proje ID | review kimlik ID... | new kimlik "Proje adı" [--example]')
    Path('products').mkdir(exist_ok=True)
    for folder in Path('products').iterdir():
        if folder.is_dir() and any((folder/sub).is_dir() for sub in ('business-rules','invariants')):
            require((folder/'catalog.json').is_file(),folder)
    projects=dict(read_catalog(p) for p in sorted(Path('products').glob('*/catalog.json')))
    build()
    if sys.argv[1]!='check':
        for p in Path('.').rglob('*.md'):
            if p.read_text(encoding='utf8').startswith(marker) and str(p) not in pages: p.unlink()
        for name,s in pages.items():
            path=Path(name)
            path.parent.mkdir(parents=True,exist_ok=True)
            require(not path.exists() or path.read_text(encoding='utf8').startswith(marker),'Elle yazılmış dosya: '+name)
            if not path.exists() or path.read_text(encoding='utf8')!=s:
                path.write_text(s,encoding='utf8')
    check()
