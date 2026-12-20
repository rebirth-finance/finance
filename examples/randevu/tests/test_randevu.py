"""Randevu örneği testleri. Kökten: python3 examples/randevu/tests/test_randevu.py

Varsayılan çalıştırma salt okunurdur: veri geçici dizinde, depo dosyaları değişmez.
--capture DİZİN yalnız aday görüntüleri depo dışındaki yeni bir dizine yazar.
Tarayıcı için Playwright ve Chromium gerekir; CHROMIUM_PATH isteğe bağlı.
"""
import json, os, sys, tempfile, threading, urllib.request, urllib.error
from pathlib import Path
from contextlib import contextmanager

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import schedule, server

capture = None
if '--capture' in sys.argv:
    capture = Path(sys.argv[sys.argv.index('--capture') + 1]).resolve()
    if capture.is_relative_to(ROOT) or capture.exists():
        raise SystemExit('--capture için depo dışında yeni bir dizin ver.')


def appt(staff='ayse', service='kesim', date='2027-01-11', time='10:00', id='X', customer='Test'):
    return dict(id=id, customer=customer, staff=staff, service=service, date=date, time=time)


def rejects(code, fn, *args, **kw):
    try:
        fn(*args, **kw)
    except schedule.Rejected as e:
        assert e.code == code, (code, e.code, e.message)
        return e
    raise AssertionError(f'reddedilmedi: {code} {args}')


# --- 1. Ekransız kural (RULE-APT-001) ---
def unit(s):
    a = appt(time='10:00')                                   # 10.00–10.30
    assert s.overlaps(a, appt(time='10:15', service='sakal'))  # içeride
    assert s.overlaps(a, appt(time='09:45'))                 # 09.45–10.15 kesişir
    assert s.overlaps(appt(service='boya', time='10:00'), appt(time='11:00'))  # uzun hizmet kapsar
    assert not s.overlaps(a, appt(time='10:30'))             # bitiş = başlangıç: çakışma değil
    assert not s.overlaps(a, appt(time='09:30'))             # 09.30–10.00 bitişik
    assert not s.overlaps(a, appt(staff='mert'))             # farklı personel
    assert not s.overlaps(a, appt(date='2027-01-12'))        # farklı gün
    base = [appt(id='A-1')]
    before = json.dumps(base)
    rejects('conflict', s.create, base, dict(appt(time='10:15', service='sakal')), 'A-2')
    assert json.dumps(base) == before                        # girdi listesi değişmez
    after, made = s.create(base, appt(time='10:30'), 'A-2')
    assert len(after) == 2 and made['id'] == 'A-2' and len(base) == 1 and s.consistent(after)
    assert not s.consistent(base + [appt(id='A-9', time='10:15', service='sakal')])
    for code, bad in [('customer', dict(customer='  ')), ('customer', dict(customer='x' * 61)), ('staff', dict(staff='zeynep')),
                      ('service', dict(service='manikür')), ('date', dict(date='2027-02-30')), ('date', dict(date='11.01.2027')),
                      ('time', dict(time='10:10')), ('time', dict(time='9:00')), ('time', dict(time='24:00')),
                      ('hours', dict(time='08:45')), ('hours', dict(time='17:45')), ('hours', dict(service='boya', time='16:45'))]:
        rejects(code, s.create, [], dict(appt(), **bad), 'A-1')
    assert s.create([], appt(service='boya', time='16:30'), 'A-1')[1]['time'] == '16:30'   # 18.00'de biter
    rejects('input', s.normalize, None)


unit(schedule)
print('kural: sınırlar, bitişik aralık, farklı personel/gün, 12 geçersiz girdi geçti')

# Negatif kontroller: bozuk kural sürümleri testi düşürmeli.
class Mutant:
    def __init__(self, overlaps):
        for k in dir(schedule):
            if not k.startswith('__'):
                setattr(self, k, getattr(schedule, k))
        self.overlaps = overlaps
        self.conflict_with = lambda lst, ap, ignore=None: next((o for o in lst if o['id'] != ignore and self.overlaps(o, ap)), None)
        self.create = lambda lst, data, nid: Mutant._create(self, lst, data, nid)
        self.consistent = lambda lst: all(not self.overlaps(a, b) for i, a in enumerate(lst) for b in lst[i + 1:])

    @staticmethod
    def _create(m, lst, data, nid):
        ap = schedule.normalize(data)
        other = m.conflict_with(lst, ap)
        if other:
            raise schedule.Rejected('conflict', 'dolu', other['id'])
        return lst + [dict(ap, id=nid)], dict(ap, id=nid)


def closed(a, b):  # bitişik aralığı da çakışma sayar
    (s1, e1), (s2, e2) = schedule.interval(a), schedule.interval(b)
    return a['staff'] == b['staff'] and a['date'] == b['date'] and s1 <= e2 and s2 <= e1
def any_staff(a, b):  # personeli yok sayar
    (s1, e1), (s2, e2) = schedule.interval(a), schedule.interval(b)
    return a['date'] == b['date'] and s1 < e2 and s2 < e1
def start_only(a, b):  # yalnız başlangıç saatini karşılaştırır
    return a['staff'] == b['staff'] and a['date'] == b['date'] and a['time'] == b['time']
def any_day(a, b):  # günü yok sayar
    (s1, e1), (s2, e2) = schedule.interval(a), schedule.interval(b)
    return a['staff'] == b['staff'] and s1 < e2 and s2 < e1
for mutant in [closed, any_staff, start_only, any_day, lambda a, b: False]:
    try:
        unit(Mutant(mutant))
    except AssertionError:
        continue
    raise RuntimeError('negatif kontrol yakalanmadı: ' + getattr(mutant, '__name__', 'kontrolsüz'))
print('kural: 5 bozuk kural sürümü yakalandı')


# --- 2. Sunucu ve kalıcılık (INV-APT-001) ---
@contextmanager
def running():
    with tempfile.TemporaryDirectory() as tmp:
        srv = server.serve(0, '127.0.0.1', Path(tmp) / 'data.json')
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            yield f'http://127.0.0.1:{srv.server_address[1]}', Path(tmp) / 'data.json'
        finally:
            srv.shutdown()
            srv.server_close()


GET = object()
def call(base, path, data=GET):
    req = urllib.request.Request(base + path, method='GET' if data is GET else 'POST',
                                 data=None if data is GET else json.dumps(data).encode(), headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


with running() as (base, data):
    st, body = call(base, '/api/state')
    assert st == 200 and len(body['appointments']) == 3 and schedule.consistent(body['appointments'])
    raw = data.read_bytes()
    st, body = call(base, '/api/appointments', dict(customer='Ayla', staff='ayse', service='kesim', date='2027-01-11', time='11:00'))
    assert st == 409 and body['code'] == 'conflict' and body['conflict'] == 'A-001' and 'Ayşe Kaya' in body['message'], body
    assert data.read_bytes() == raw                          # ret dosyayı değiştirmez
    for bad in [dict(customer='', staff='ayse', service='kesim', date='2027-01-11', time='12:00'), 'metin', None]:
        st, body = call(base, '/api/appointments', bad)
        assert st == 422 and data.read_bytes() == raw, (bad, st, body)
    req = urllib.request.Request(base + '/api/appointments', method='POST', data=b'{bozuk', headers={'Content-Type': 'application/json'})
    try:
        urllib.request.urlopen(req, timeout=5); raise AssertionError('bozuk JSON kabul edildi')
    except urllib.error.HTTPError as e:
        assert e.code == 422 and data.read_bytes() == raw
    st, body = call(base, '/api/appointments', dict(customer='Ayla', staff='ayse', service='kesim', date='2027-01-11', time='11:30'))
    assert st == 201 and body['appointment']['id'] == 'A-004'   # boya 10.00–11.30 ile bitişik
    st, body = call(base, '/api/appointments', dict(customer='Ayla', staff='deniz', service='kesim', date='2027-01-11', time='10:00'))
    assert st == 201                                          # farklı personel aynı saat
    # Eşzamanlı 12 istek aynı boş aralığa: yalnız biri kabul edilir.
    results = []
    def race(i):
        results.append(call(base, '/api/appointments', dict(customer=f'Yarış {i}', staff='mert', service='kesim', date='2027-01-12', time='13:00')))
    threads = [threading.Thread(target=race, args=(i,)) for i in range(12)]
    [t.start() for t in threads]; [t.join() for t in threads]
    assert sorted(s for s, _ in results) == [201] + [409] * 11, [s for s, _ in results]
    stored = json.loads(data.read_text())['appointments']
    assert schedule.consistent(stored) and len(stored) == 6 and len({a['id'] for a in stored}) == 6
print('sunucu: çakışma 409, geçersiz 422, ret sonrası dosya bayt bayt aynı, 12 eşzamanlı istekte tek kabul geçti')



# --- 4. T02 · Değiştirme kuralı (RULE-APT-002) ---
def unit2(s):
    base = [appt(id='A-1', time='10:00'), appt(id='A-2', time='11:00'), appt(id='A-3', staff='mert', time='10:00')]
    frozen = json.dumps(base)
    def move(i, **kw):
        cur = next(a for a in base if a['id'] == i)
        return s.reschedule(base, i, dict(kw, **{'from': dict(date=cur['date'], time=cur['time'])}))
    lst, a = move('A-1', time='10:15')                       # kendi eski aralığıyla örtüşmesi serbest
    assert a == dict(base[0], time='10:15') and lst[0]['time'] == '10:15' and len(lst) == 3 and s.consistent(lst)
    lst, a = move('A-1', time='10:30')                       # A-2 (11.00) ile bitişik
    assert a['time'] == '10:30' and [x['id'] for x in lst] == ['A-1', 'A-2', 'A-3']
    lst, a = move('A-2', date='2027-01-12')                  # yalnız tarih
    assert a['date'] == '2027-01-12' and a['time'] == '11:00'
    e = rejects('conflict', move, 'A-1', time='10:45')       # A-2 ile kesişir
    assert e.conflict == 'A-2'
    rejects('conflict', move, 'A-2', time='09:45')
    rejects('unchanged', move, 'A-1', time='10:00')
    rejects('hours', move, 'A-1', time='17:45')
    rejects('time', move, 'A-1', time='10:05')
    rejects('date', move, 'A-1', date='2027-02-29')
    rejects('not_found', s.reschedule, base, 'A-9', dict(time='12:00', **{'from': dict(date='2027-01-11', time='10:00')}))
    rejects('stale', s.reschedule, base, 'A-1', dict(time='12:00', **{'from': dict(date='2027-01-11', time='09:00')}))
    rejects('stale', s.reschedule, base, 'A-1', dict(time='12:00'))
    rejects('input', s.reschedule, base, 'A-1', dict(staff='mert', time='12:00', **{'from': dict(date='2027-01-11', time='10:00')}))
    rejects('input', s.reschedule, base, 'A-1', None)
    lst, a = move('A-3', time='11:00')                       # farklı personelin aynı saati serbest
    assert a['staff'] == 'mert'
    assert json.dumps(base) == frozen                        # hiçbir durumda girdi listesi değişmez


unit2(schedule)
print('değiştirme kuralı: kendi aralığı, bitişik, yalnız tarih, çakışma, değişmeyen, bayat, bulunamayan, 8 geçersiz girdi geçti')

import types
def mutant2(fn):
    m = types.SimpleNamespace(**{k: getattr(schedule, k) for k in dir(schedule) if not k.startswith('__')})
    m.reschedule = fn
    return m
def no_ignore(lst, i, ch):                                   # kendini de çakışma sayar
    cur = next(a for a in lst if a['id'] == i)
    moved = schedule.normalize(dict(cur, date=ch.get('date', cur['date']), time=ch.get('time', cur['time'])))
    if schedule.conflict_with(lst, moved):
        raise schedule.Rejected('conflict', 'dolu')
    return [dict(moved, id=i) if a['id'] == i else a for a in lst], dict(moved, id=i)
def in_place(lst, i, ch):                                    # önce kaydı değiştirir, sonra denetler
    cur = next(a for a in lst if a['id'] == i)
    old = (cur['date'], cur['time'])
    cur.update(date=ch.get('date', cur['date']), time=ch.get('time', cur['time']))
    if (cur['date'], cur['time']) == old:
        raise schedule.Rejected('unchanged', 'x')
    other = schedule.conflict_with(lst, cur, ignore=i)
    if other:
        raise schedule.Rejected('conflict', 'dolu', other['id'])
    return lst, cur
def no_check(lst, i, ch):                                    # çakışma denetimi yok
    cur = next(a for a in lst if a['id'] == i)
    moved = dict(cur, date=ch.get('date', cur['date']), time=ch.get('time', cur['time']))
    return [moved if a['id'] == i else a for a in lst], moved
def no_stale(lst, i, ch):                                    # bayat ekranı denetlemez
    cur = next(a for a in lst if a['id'] == i)
    return schedule.reschedule(lst, i, dict(ch, **{'from': dict(date=cur['date'], time=cur['time'])}))
for bad in [no_ignore, in_place, no_check, no_stale]:
    try:
        unit2(mutant2(bad))
    except (AssertionError, schedule.Rejected, StopIteration, KeyError):
        continue
    raise RuntimeError('değiştirme negatif kontrolü yakalanmadı: ' + bad.__name__)
print('değiştirme kuralı: 4 bozuk sürüm yakalandı')


# --- 5. T02 · Sunucu: atomik değiştirme ---
def move_api(base, i, date, time, frm):
    return call(base, f'/api/appointments/{i}/reschedule', {'date': date, 'time': time, 'from': frm})

with running() as (base, data):
    raw = data.read_bytes()
    A3 = dict(date='2027-01-11', time='14:30')
    for args, code in [(('A-003', '2027-01-11', '10:30', A3), 409), (('A-003', '2027-01-11', '17:45', A3), 422),
                       (('A-003', '2027-01-11', '15:00', dict(date='2027-01-11', time='14:00')), 409),
                       (('A-099', '2027-01-11', '15:00', A3), 404), (('A-003', '2027-01-11', '14:30', A3), 422)]:
        st, body = move_api(base, *args)
        assert st == code and data.read_bytes() == raw, (args, st, body)
    st, body = move_api(base, 'A-003', '2027-01-11', '10:30', A3)
    assert body['code'] == 'conflict' and body['conflict'] == 'A-001' and 'eski saatinde kaldı' in body['message']
    st, body = move_api(base, 'A-003', '2027-01-11', '11:30', A3)       # boya 10.00–11.30 ile bitişik
    assert st == 200 and body['appointment'] == dict(id='A-003', customer='Selin Yıldız', staff='ayse', service='kesim', date='2027-01-11', time='11:30')
    st, again = move_api(base, 'A-003', '2027-01-11', '16:00', A3)      # eski 'from' artık bayat
    assert st == 409 and again['code'] == 'stale'
    stored = json.loads(data.read_text())['appointments']
    assert [a['id'] for a in stored] == ['A-001', 'A-002', 'A-003'] and stored[2]['time'] == '11:30'
    # Eşzamanlı: 6 oluşturma ve aynı randevuyu 6 kez taşıma, hepsi aynı boş aralığa (Mert, 12.00).
    # Taşıma önce kazanırsa diğer taşımalar bayat, oluşturmalar çakışma; oluşturma kazanırsa taşımalar çakışma alır.
    results = []
    jobs = [lambda: call(base, '/api/appointments', dict(customer='Yeni', staff='mert', service='kesim', date='2027-01-11', time='12:00')),
            lambda: move_api(base, 'A-002', '2027-01-11', '12:00', dict(date='2027-01-11', time='10:00'))]
    threads = [threading.Thread(target=lambda j=j: results.append(j())) for j in jobs * 6]
    [t.start() for t in threads]; [t.join() for t in threads]
    codes = sorted(st for st, _ in results)
    assert codes.count(200) + codes.count(201) == 1 and codes.count(409) == 11, codes
    stored = json.loads(data.read_text())['appointments']
    assert schedule.consistent(stored), stored
    assert len([a for a in stored if a['staff'] == 'mert' and a['date'] == '2027-01-11' and a['time'] == '12:00']) == 1
print('değiştirme sunucusu: 5 ret türünde dosya bayt bayt aynı, bitişik taşıma, bayat istek, eşzamanlı oluşturma+değiştirme geçti')

# --- 3. Tarayıcı: telefon ve masaüstü aynı sunucuda ---
from playwright.sync_api import sync_playwright, expect

LAYOUT = '''w=>{const bad=[];  // w: cihazın CSS genişliği; mobil öykünmede innerWidth içerikle büyüyebilir
 if(innerWidth>w+0.5||document.documentElement.scrollWidth>w)bad.push('yatay kaydırma');
 const shown=e=>!e.closest('[hidden]')&&getComputedStyle(e).display!=='none';
 for(const e of [...document.querySelectorAll('header,form,section.day,input,select,button,li,#message:not(:empty),#editMessage:not(:empty)')].filter(shown)){
  const b=e.getBoundingClientRect(); if(b.width<=0||b.left<-0.5||b.right>w+0.5)bad.push(e.id||e.tagName)}
 const forms=[...document.querySelectorAll('main>form')].filter(shown);
 if(forms.length!==1)bad.push('görünen form sayısı '+forms.length);
 const f=forms[0].getBoundingClientRect(),d=document.querySelector('section.day').getBoundingClientRect();
 if(f.left<d.right&&d.left<f.right&&f.top<d.bottom&&d.top<f.bottom)bad.push('çakışan bloklar');
 return bad}'''


def fill(page, customer, staff, service, time, date='2027-01-11'):
    page.fill('#customer', customer)
    page.select_option('#staff', staff)
    page.select_option('#service', service)
    page.fill('#date', date)
    page.locator('#date').dispatch_event('change')
    page.select_option('#time', time)
    page.click('#submit')


def check_labels(page):
    expect(page.locator('#prototype')).to_have_text('Prototip')
    expect(page.locator('#synthetic')).to_have_text('Sentetik veri')
    w = page.viewport_size['width']
    assert not page.evaluate(LAYOUT, w), page.evaluate(LAYOUT, w)


shots = {}
with running() as (base, data), sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    phone = browser.new_context(viewport=dict(width=390, height=844), is_mobile=True, has_touch=True, locale='tr-TR').new_page()
    desk = browser.new_context(viewport=dict(width=1366, height=900), locale='tr-TR').new_page()
    for p in (phone, desk):
        p.set_default_timeout(5000)
        p.goto(base + '/')
        expect(p.locator('[data-staff=ayse] li')).to_have_count(2)
        check_labels(p)
    # Telefonda oluştur
    fill(phone, 'Zeynep Arslan', 'deniz', 'kesim', '11:00')
    expect(phone.locator('#message')).to_have_attribute('data-kind', 'ok')
    expect(phone.locator('#message')).to_contain_text('Deniz Aydın · 11.00–11.30')
    expect(phone.locator('[data-staff=deniz] li.new')).to_contain_text('11.00–11.30Zeynep Arslan · Saç kesimi')
    expect(phone.locator('#customer')).to_have_value('')
    check_labels(phone)
    shots['mobile-created'] = phone.screenshot(full_page=True)
    # Masaüstünde aynı personele çakışan saat: reddedilir, mevcut randevu korunur
    fill(desk, 'Burak Koç', 'deniz', 'sakal', '11:15')
    expect(desk.locator('#message')).to_have_attribute('data-kind', 'error')
    expect(desk.locator('#message')).to_have_text('Bu saat dolu: Deniz Aydın · 11.01.2027 · 11.00–11.30. Başka saat veya personel seç.')
    expect(desk.locator('[data-staff=deniz] li')).to_have_count(1)
    expect(desk.locator('[data-staff=deniz] li.conflict')).to_contain_text('Zeynep Arslan')
    expect(desk.locator('#customer')).to_have_value('Burak Koç')          # form bilgisi kaybolmaz
    check_labels(desk)
    shots['desktop-conflict'] = desk.screenshot(full_page=True)
    # Bitişik saat ve farklı personel kabul edilir
    fill(desk, 'Burak Koç', 'deniz', 'sakal', '11:30')
    expect(desk.locator('#message')).to_have_attribute('data-kind', 'ok')
    fill(desk, 'Ece Kurt', 'mert', 'kesim', '11:00')
    expect(desk.locator('#message')).to_have_attribute('data-kind', 'ok')
    shots['desktop-created'] = desk.screenshot(full_page=True)
    # Telefon yenilenince masaüstündeki kayıtları görür, ardından çakışma telefonda da reddedilir
    phone.reload()
    expect(phone.locator('[data-staff=deniz] li')).to_have_count(2)
    fill(phone, 'Kerem Aksoy', 'mert', 'boya', '10:00')
    expect(phone.locator('#message')).to_have_attribute('data-kind', 'error')
    expect(phone.locator('#message')).to_contain_text('Mert Demir · 11.01.2027 · 10.00–10.30')
    check_labels(phone)
    shots['mobile-conflict'] = phone.screenshot(full_page=True)
    # İstemci doğrulaması ve başka gün
    fill(phone, '   ', 'ayse', 'kesim', '12:00')
    expect(phone.locator('#message')).to_have_text('Müşteri adı gerekli.')
    phone.fill('#date', '2027-01-12'); phone.locator('#date').dispatch_event('change')
    expect(phone.locator('.empty')).to_have_count(3)
    stored = json.loads(data.read_text())['appointments']
    assert len(stored) == 6 and schedule.consistent(stored)
    # Negatif kontroller: arayüz hataları denetimi düşürmeli
    for mutation in ['document.getElementById("synthetic").remove()', 'document.querySelector("main").style.minWidth="900px"',
                     'document.querySelector("main").style.display="block";document.querySelector("section.day").style.marginTop="-300px"']:
        desk.evaluate(mutation) if 'minWidth' not in mutation else phone.evaluate(mutation)
        page = phone if 'minWidth' in mutation else desk
        try:
            page.set_default_timeout(1000)
            check_labels(page)
        except AssertionError:
            pass
        else:
            raise RuntimeError('arayüz negatif kontrolü yakalanmadı: ' + mutation)
        page.set_default_timeout(5000)
        page.reload()
    print('tarayıcı:', browser.version, '· 390 ve 1366 aynı sunucu: oluşturma, çapraz cihaz çakışma reddi, bitişik ve farklı personel, 3 arayüz negatif kontrolü geçti')
    browser.close()


# --- 6. T02 · Tarayıcı: telefonda taşı, masaüstünde bayat ve çakışan değişiklik reddedilir ---
def edit(page, appt_id, date, time):
    page.click(f'button[data-edit="{appt_id}"]')
    expect(page.locator('#edit')).to_be_visible()
    expect(page.locator('#create')).to_be_hidden()
    page.fill('#editDate', date)
    page.select_option('#editTime', time)
    page.click('#save')


def edit_error(page, text):
    expect(page.locator('#editMessage')).to_be_visible()
    expect(page.locator('#editMessage')).to_have_attribute('data-kind', 'error')
    expect(page.locator('#editMessage')).to_contain_text(text)
    expect(page.locator('#edit')).to_be_visible()


with running() as (base, data), sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    phone = browser.new_context(viewport=dict(width=390, height=844), is_mobile=True, has_touch=True, locale='tr-TR').new_page()
    desk = browser.new_context(viewport=dict(width=1366, height=900), locale='tr-TR').new_page()
    for p in (phone, desk):
        p.set_default_timeout(5000)
        p.goto(base + '/')
        expect(p.locator('button[data-edit]')).to_have_count(3)
    # Telefonda saat değiştir
    edit(phone, 'A-003', '2027-01-11', '16:00')
    expect(phone.locator('#edit')).to_be_hidden()
    expect(phone.locator('#message')).to_have_text('Randevu taşındı: Selin Yıldız · Ayşe Kaya · Saç kesimi · 11.01.2027 16.00–16.30')
    expect(phone.locator('[data-staff=ayse] li.new')).to_contain_text('16.00–16.30Selin Yıldız')
    expect(phone.locator('[data-staff=ayse] li')).to_have_count(2)
    check_labels(phone)
    shots['mobile-rescheduled'] = phone.screenshot(full_page=True)
    after_phone = data.read_bytes()
    # Masaüstü eski ekranla aynı randevuyu değiştirmeye çalışır: bayat, değişmez
    expect(desk.locator('[data-staff=ayse] li[data-id="A-003"]')).to_contain_text('14.30')
    edit(desk, 'A-003', '2027-01-11', '15:00')
    edit_error(desk, 'başka bir yerde değişti')
    expect(desk.locator('#editSummary')).to_contain_text('16.00–16.30')
    expect(desk.locator('[data-staff=ayse] li[data-id="A-003"]')).to_contain_text('16.00–16.30')
    assert data.read_bytes() == after_phone
    # Güncel bilgiyle çakışan saate taşıma: reddedilir, randevu 16.00'da kalır
    desk.select_option('#editTime', '10:30'); desk.click('#save')
    edit_error(desk, 'Bu saat dolu: Ayşe Kaya · 11.01.2027 · 10.00–11.30. Randevu eski saatinde kaldı.')
    expect(desk.locator('[data-staff=ayse] li.conflict')).to_contain_text('Elif Şahin')
    expect(desk.locator('[data-staff=ayse] li[data-id="A-003"]')).to_contain_text('16.00–16.30')
    expect(desk.locator('#editDate')).to_have_value('2027-01-11')
    expect(desk.locator('#editTime')).to_have_value('10:30')               # kullanıcının seçimi korunur
    assert data.read_bytes() == after_phone
    check_labels(desk)
    shots['desktop-reschedule-conflict'] = desk.screenshot(full_page=True)
    # Negatif kontrol: hata mesajı gizlenirse denetim düşmeli
    desk.evaluate('document.getElementById("editMessage").hidden=true')
    try:
        desk.set_default_timeout(1000); edit_error(desk, 'Bu saat dolu')
    except AssertionError:
        pass
    else:
        raise RuntimeError('gizli hata mesajı yakalanmadı')
    desk.set_default_timeout(5000); desk.evaluate('document.getElementById("editMessage").hidden=false')
    # Aynı saatte başka güne taşı: geçer ve görünüm yeni güne geçer
    desk.fill('#editDate', '2027-01-12'); desk.click('#save')
    expect(desk.locator('#date')).to_have_value('2027-01-12')
    expect(desk.locator('#message')).to_contain_text('Randevu taşındı: Selin Yıldız · Ayşe Kaya · Saç kesimi · 12.01.2027 10.30–11.00')
    expect(desk.locator('[data-staff=ayse] li')).to_have_count(1)
    shots['desktop-rescheduled'] = desk.screenshot(full_page=True)
    # Vazgeç: hiçbir şey değişmez
    before = data.read_bytes()
    desk.fill('#date', '2027-01-11'); desk.locator('#date').dispatch_event('change')
    desk.click('button[data-edit="A-001"]'); desk.select_option('#editTime', '15:00'); desk.click('#cancel')
    expect(desk.locator('#create')).to_be_visible(); expect(desk.locator('#edit')).to_be_hidden()
    assert data.read_bytes() == before
    # Telefon yenilenince güncel programı görür, yeni oluşturma da kurala uyar
    phone.reload()
    expect(phone.locator('[data-staff=ayse] li')).to_have_count(1)
    fill(phone, 'Nazlı Er', 'ayse', 'kesim', '16:00')
    expect(phone.locator('#message')).to_have_attribute('data-kind', 'ok')     # Selin 12 Ocak'a taşındı, 16.00 boş
    stored = json.loads(data.read_text())['appointments']
    assert schedule.consistent(stored) and next(a for a in stored if a['id'] == 'A-003')['date'] == '2027-01-12'
    print('değiştirme tarayıcısı: telefonda taşıma, masaüstünde bayat ve çakışma reddi (dosya aynı, seçim korunur), başka güne taşıma, vazgeç, 1 negatif kontrol geçti')
    browser.close()

if capture:
    capture.mkdir(parents=True)
    for name, png in shots.items():
        (capture / f'{name}.png').write_bytes(png)
    print('aday görüntüler:', capture)
