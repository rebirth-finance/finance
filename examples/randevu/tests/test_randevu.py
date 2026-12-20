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


def appointments_of(data):
    stored = json.loads(data.read_text())
    return stored['next'], stored['appointments']


def only_request_added(before, after, rid):
    """Kimlikli ret: randevular, sayaç ve diğer her alan aynı; requests'e yalnız bu kimliğin ret kaydı eklenir."""
    b, a = json.loads(before), json.loads(after)
    assert {k: v for k, v in a.items() if k != 'requests'} == {k: v for k, v in b.items() if k != 'requests'}, 'ret randevuları değiştirdi'
    old, new = b.get('requests', {}), a.get('requests', {})
    assert set(new) - set(old) == {rid} and all(new[k] == old[k] for k in old), 'requests beklenmedik biçimde değişti'
    assert new[rid]['status'] == 'rejected'


def as_previous_version(data, rid, drop_status=False):
    """Test hazırlığı: istek kaydını önceki sürümün yazdığı biçime çevirir (ilk sonuç anlık görüntüsü yok)."""
    stored = json.loads(data.read_text())
    entry = stored['requests'][rid]
    entry.pop('result')
    if drop_status:
        entry.pop('status')
    data.write_text(json.dumps(stored, ensure_ascii=False, indent=2))


class delayed_write:
    """Sunucudaki yazmayı kilit alınmadan önce bekletir. forward(), tarayıcının POST gövdesini tek seferde
    sunucuya iletir, işleyiciye girildiğini görünce tarayıcı bağlantısını keser."""
    def __init__(self, method):
        self.method, self.gate, self.entered, self.threads = method, threading.Event(), threading.Event(), []

    def __enter__(self):
        self.original = getattr(server.Store, self.method)
        hold = self
        def waiting(store, *args):
            hold.entered.set()
            hold.gate.wait(15)
            return hold.original(store, *args)
        setattr(server.Store, self.method, waiting)
        return self

    def forward(self, base):
        def handle(route):
            body, url = json.loads(route.request.post_data), route.request.url
            def send():   # tarayıcının gövdesi tek seferde; sunucu bekletirken zaman aşımına düşmesin
                req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST', headers={'Content-Type': 'application/json'})
                try:
                    urllib.request.urlopen(req, timeout=30).read()
                except urllib.error.HTTPError:
                    pass            # geciken ret: sonucu doğrulama okur
            t = threading.Thread(target=send, daemon=True)
            t.start(); self.threads.append(t)
            assert self.entered.wait(5), 'sunucu işleyicisine girilmedi'
            route.abort('connectionreset')
        return handle

    def release(self):
        self.gate.set()
        for t in self.threads:
            t.join(10)

    def __exit__(self, *exc):
        self.gate.set()
        setattr(server.Store, self.method, self.original)
        return False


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
print('sunucu: çakışma 409, geçersiz 422, kimliksiz ret sonrası dosya bayt bayt aynı, 12 eşzamanlı istekte tek kabul geçti')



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
print('değiştirme sunucusu: kimliksiz 5 ret türünde dosya bayt bayt aynı, bitişik taşıma, bayat istek, eşzamanlı oluşturma+değiştirme geçti')

# --- 3. Tarayıcı: telefon ve masaüstü aynı sunucuda ---
from playwright.sync_api import sync_playwright, expect

LAYOUT = '''w=>{const bad=[];  // w: cihazın CSS genişliği; mobil öykünmede innerWidth içerikle büyüyebilir
 if(innerWidth>w+0.5||document.documentElement.scrollWidth>w)bad.push('yatay kaydırma');
 const shown=e=>!e.closest('[hidden]')&&getComputedStyle(e).display!=='none';
 for(const e of [...document.querySelectorAll('header,form,section.day,input,select,button,li,#message:not(:empty),#editMessage:not(:empty),#sync')].filter(shown)){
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


def expect_created(page, customer, staff, staff_name, span, timeout=5000):
    """Bu gönderimin kendi sonucunu bekler: mesajda bu müşteri ve saat, programda bu satır, form yeni girişe hazır.
    Yalnız data-kind=ok beklemek önceki gönderimin başarı mesajıyla geçebilir."""
    expect(page.locator('#message')).to_have_text(f'Randevu oluşturuldu: {customer} · {staff_name} · {span}', timeout=timeout)
    expect(page.locator(f'[data-staff={staff}] li', has_text=customer)).to_contain_text(span, timeout=timeout)
    expect(page.locator('#submit')).to_be_enabled(timeout=timeout)
    expect(page.locator('#customer')).to_have_value('', timeout=timeout)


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
    expect_created(phone, 'Zeynep Arslan', 'deniz', 'Deniz Aydın', '11.00–11.30')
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
    expect(desk.locator('#submit')).to_be_enabled()
    check_labels(desk)
    shots['desktop-conflict'] = desk.screenshot(full_page=True)
    # Bitişik saat ve farklı personel kabul edilir
    fill(desk, 'Burak Koç', 'deniz', 'sakal', '11:30')
    expect_created(desk, 'Burak Koç', 'deniz', 'Deniz Aydın', '11.30–11.45')
    # Negatif kontrol: ikinci yanıt sunucuda bekletilir. Yalnız data-kind=ok beklemek Burak'ın eski mesajıyla geçer;
    # bu, Ece'nin kaydına kanıt sayılamaz. Gönderime özgü bekleme yanıt gelene kadar geçmemeli.
    with delayed_write('create') as hold:
        fill(desk, 'Ece Kurt', 'mert', 'kesim', '11:00')
        assert hold.entered.wait(5)
        expect(desk.locator('#message')).to_have_attribute('data-kind', 'ok')          # zayıf bekleme geçiyor
        assert desk.locator('#message').inner_text().startswith('Randevu oluşturuldu: Burak Koç')
        expect(desk.locator('#submit')).to_be_disabled()
        try:
            expect_created(desk, 'Ece Kurt', 'mert', 'Mert Demir', '11.00–11.30', timeout=1200)
        except AssertionError:
            pass
        else:
            raise RuntimeError('eski başarı mesajı Ece için kanıt sayıldı')
        hold.release()
    expect_created(desk, 'Ece Kurt', 'mert', 'Mert Demir', '11.00–11.30')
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
    print('tarayıcı:', browser.version, '· 390 ve 1366 aynı sunucu: oluşturma, çapraz cihaz çakışma reddi, bitişik ve farklı personel, gönderime özgü bekleme (geciken ikinci yanıtta eski mesaj kanıt sayılmaz), 3 arayüz negatif kontrolü geçti')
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
    after_phone = appointments_of(data)
    # Masaüstü eski ekranla aynı randevuyu değiştirmeye çalışır: bayat, değişmez
    expect(desk.locator('[data-staff=ayse] li[data-id="A-003"]')).to_contain_text('14.30')
    edit(desk, 'A-003', '2027-01-11', '15:00')
    edit_error(desk, 'başka bir yerde değişti')
    expect(desk.locator('#editSummary')).to_contain_text('16.00–16.30')
    expect(desk.locator('[data-staff=ayse] li[data-id="A-003"]')).to_contain_text('16.00–16.30')
    assert appointments_of(data) == after_phone
    # Güncel bilgiyle çakışan saate taşıma: reddedilir, randevu 16.00'da kalır
    desk.select_option('#editTime', '10:30'); desk.click('#save')
    edit_error(desk, 'Bu saat dolu: Ayşe Kaya · 11.01.2027 · 10.00–11.30. Randevu eski saatinde kaldı.')
    expect(desk.locator('[data-staff=ayse] li.conflict')).to_contain_text('Elif Şahin')
    expect(desk.locator('[data-staff=ayse] li[data-id="A-003"]')).to_contain_text('16.00–16.30')
    expect(desk.locator('#editDate')).to_have_value('2027-01-11')
    expect(desk.locator('#editTime')).to_have_value('10:30')               # kullanıcının seçimi korunur
    assert appointments_of(data) == after_phone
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
    expect_created(phone, 'Nazlı Er', 'ayse', 'Ayşe Kaya', '16.00–16.30')         # Selin 12 Ocak'a taşındı, 16.00 boş
    stored = json.loads(data.read_text())['appointments']
    assert schedule.consistent(stored) and next(a for a in stored if a['id'] == 'A-003')['date'] == '2027-01-12'
    print('değiştirme tarayıcısı: telefonda taşıma, masaüstünde bayat ve çakışma reddi (randevular aynı, seçim korunur), başka güne taşıma, vazgeç, 1 negatif kontrol geçti')
    browser.close()
# --- 7. Belirsiz yazma sonucu · oluşturma (v1.2 · AGENTS 9, docs/04) · 390 ve 1366 ---
# Yalnız ekran ve kalıcı kayıt üzerinden sınar; eski kodda da çalıştırılabilir.

def uncertain(width):
    with running() as (base, data), sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        ctx = dict(viewport=dict(width=width, height=900 if width > 400 else 844), locale='tr-TR')
        if width < 400:
            ctx.update(is_mobile=True, has_touch=True)
        page = browser.new_context(**ctx).new_page()
        page.set_default_timeout(5000)
        posts = []
        page.on('request', lambda r: posts.append(r.post_data) if r.method == 'POST' and r.url.endswith('/api/appointments') else None)
        stored = lambda: json.loads(data.read_text())['appointments']
        named = lambda name: [a for a in stored() if a['customer'] == name]
        msg = page.locator('#message')
        page.goto(base + '/')
        expect(page.locator('[data-staff=ayse] li')).to_have_count(2)

        # A · Yazma başarılı, sonraki liste yenilemesi kesiliyor
        page.route('**/api/state', lambda route: route.abort())
        fill(page, 'Ayla Demir', 'ayse', 'kesim', '16:00')
        expect(msg).to_have_attribute('data-kind', 'ok')
        expect(msg).to_have_text('Randevu oluşturuldu: Ayla Demir · Ayşe Kaya · 16.00–16.30')
        expect(page.locator('#sync')).to_be_visible()
        expect(page.locator('#sync')).to_contain_text('Liste yenilenemedi')
        expect(page.locator('[data-staff=ayse] li.new')).to_contain_text('Ayla Demir')
        assert len(named('Ayla Demir')) == 1 and len(posts) == 1, (named('Ayla Demir'), len(posts))
        check_labels(page)
        page.unroute('**/api/state')
        page.click('#syncRetry')
        expect(page.locator('#sync')).to_be_hidden()
        expect(page.locator('[data-staff=ayse] li')).to_have_count(3)

        # B · Sunucu yazdı, yazma yanıtı kayboldu: kayıt salt okunur doğrulanır, ikinci yazma yok
        def lost(route):
            route.fetch()          # istek sunucuya ulaşır ve yazılır
            route.abort('connectionreset')
        page.route('**/api/appointments', lost)
        n = len(posts)
        fill(page, 'Bora Ak', 'mert', 'kesim', '16:00')
        expect(msg).to_have_attribute('data-kind', 'ok')
        expect(msg).to_have_text('Randevu kaydedildi (yanıt kaybolmuştu, kayıt sunucudan doğrulandı): Bora Ak · Mert Demir · 16.00–16.30')
        assert len(named('Bora Ak')) == 1 and len(posts) == n + 1
        expect(page.locator('[data-staff=mert] li.new')).to_contain_text('Bora Ak')

        # C · Yanıt kayboldu ve doğrulama da kesildi: kesin ret yok, durum kontrolü sunulur
        page.route('**/api/requests/**', lambda route: route.abort())
        n = len(posts)
        fill(page, 'Cem Su', 'deniz', 'kesim', '16:00')
        expect(msg).to_have_attribute('data-kind', 'unknown')
        expect(msg).to_contain_text('Sonuç doğrulanamadı')
        expect(page.locator('#check')).to_be_visible()
        assert 'kaydedilmedi' not in msg.inner_text()
        assert len(named('Cem Su')) == 1 and len(posts) == n + 1
        check_labels(page)
        # Kullanıcı aynı bilgilerle yeniden gönderirse aynı istek kimliği kullanılır: çift kayıt yok
        page.unroute('**/api/appointments')
        page.click('#submit')
        expect(msg).to_have_attribute('data-kind', 'ok')
        expect(msg).to_contain_text('Bu istek zaten kaydedilmişti, yeni kayıt oluşmadı: Cem Su')
        assert len(named('Cem Su')) == 1 and len(posts) == n + 2
        assert json.loads(posts[-1])['request_id'] == json.loads(posts[-2])['request_id']
        page.unroute('**/api/requests/**')

        # D · İstek sunucuya hiç ulaşmadı: 404 yalnız 'henüz sonuç yok' demektir; kesin ret gösterilmez
        page.route('**/api/appointments', lambda route: route.abort())
        before = data.read_bytes(); n = len(posts)
        fill(page, 'Dila Er', 'ayse', 'kesim', '17:00')
        expect(msg).to_have_attribute('data-kind', 'unknown')
        expect(msg).to_contain_text('Henüz doğrulanamadı')
        assert 'kaydedilmedi' not in msg.inner_text().replace('kaydedilmediğini varsayma', '')
        expect(page.locator('#check')).to_be_visible(); expect(page.locator('#resend')).to_be_visible()
        assert data.read_bytes() == before
        page.unroute('**/api/appointments')
        page.click('#check')                                    # hâlâ sonuç yok: yine belirsiz, POST yok
        expect(msg).to_contain_text('Henüz doğrulanamadı')
        assert len(posts) == n + 1
        page.click('#resend')                                   # aynı kimlikle güvenli yeniden gönderim
        expect(msg).to_have_text('Randevu oluşturuldu: Dila Er · Ayşe Kaya · 17.00–17.30')
        assert len(named('Dila Er')) == 1 and len(posts) == n + 2
        assert json.loads(posts[-1])['request_id'] == json.loads(posts[-2])['request_id']

        # E · Kesin çakışma reddi korunur; liste yenilenemese de ret mesajı değişmez
        page.route('**/api/state', lambda route: route.abort())
        before = data.read_bytes()
        fill(page, 'Ege Tan', 'ayse', 'sakal', '16:15')
        expect(msg).to_have_attribute('data-kind', 'error')
        expect(msg).to_have_text('Bu saat dolu: Ayşe Kaya · 11.01.2027 · 16.00–16.30. Başka saat veya personel seç.')
        expect(page.locator('#sync')).to_be_visible()
        only_request_added(before, data.read_bytes(), json.loads(posts[-1])['request_id'])   # kimlikli ret: yalnız requests
        check_labels(page)
        page.unroute('**/api/state')
        # G · Geciken yazma (negatif kontrol): sunucu işleyiciye girdi ama kilitten önce bekliyor, istemci bağlantısı kesildi.
        # Doğrulama 404 alır ve liste yenilenir; ardından yazma uygulanır. Ekranda kesin ret kalmamalı, kontrol tek POST ile doğrular.
        n = len(posts)
        with delayed_write('create') as hold:
            page.route('**/api/appointments', hold.forward(base))
            fill(page, 'Gül Ay', 'mert', 'kesim', '17:00')
            expect(msg).to_have_attribute('data-kind', 'unknown')
            expect(msg).to_contain_text('Henüz doğrulanamadı')
            expect(page.locator('#sync')).to_be_hidden()                       # liste yenilemesi tamamlandı
            assert named('Gül Ay') == [] and hold.entered.is_set()
            hold.release()
            assert len(named('Gül Ay')) == 1                                    # ilk yazma şimdi uygulandı
            assert 'kaydedilmedi' not in msg.inner_text().replace('kaydedilmediğini varsayma', '')
            expect(msg).to_have_attribute('data-kind', 'unknown')
            page.unroute('**/api/appointments')
        page.click('#check')
        expect(msg).to_have_text('Randevu kaydedildi (yanıt kaybolmuştu, kayıt sunucudan doğrulandı): Gül Ay · Mert Demir · 17.00–17.30')
        assert len(posts) == n + 1 and len(named('Gül Ay')) == 1
        check_labels(page)
        # H · Geciken yazma sonunda kesin reddedilir: kontrol reddi kesin olarak gösterir, kayıt oluşmaz
        n = len(posts); before = appointments_of(data)
        with delayed_write('create') as hold:
            page.route('**/api/appointments', hold.forward(base))
            fill(page, 'Hale Su', 'mert', 'sakal', '17:15')
            expect(msg).to_contain_text('Henüz doğrulanamadı')
            hold.release()
            page.unroute('**/api/appointments')
        page.click('#check')
        expect(msg).to_have_attribute('data-kind', 'error')
        expect(msg).to_have_text('Bu saat dolu: Mert Demir · 11.01.2027 · 17.00–17.30. Başka saat veya personel seç.')
        assert appointments_of(data) == before and len(posts) == n + 1
        assert schedule.consistent(stored())
        browser.close()


failures = {}
for width in (390, 1366):
    try:
        uncertain(width)
    except Exception as e:
        failures[width] = f'{type(e).__name__}: {str(e).splitlines()[0][:300] if str(e) else ""}'
for width, error in failures.items():
    print(f'belirsiz yazma {width} px BAŞARISIZ · {error}')
assert not failures, 'belirsiz yazma senaryoları başarısız'
print('belirsiz yazma: 390 ve 1366 px · başarılı yazma + kesik yenileme, yazma sonrası kayıp yanıt, kayıp yanıt + kesik doğrulama ve aynı kimlikle tekrar, ulaşmayan istek (belirsiz kalır), kesin çakışma + kesik yenileme (yalnız requests değişir), geciken yazma (negatif kontrol) ve geciken ret geçti')


# --- 8. Tekrar koruması ve salt okunur doğrulama (sunucu) ---
with running() as (base, data):
    body = dict(request_id='rid-0001-aaaa', customer='Tekrar', staff='deniz', service='kesim', date='2027-01-12', time='09:00')
    st1, r1 = call(base, '/api/appointments', body)
    raw = data.read_bytes()
    st2, r2 = call(base, '/api/appointments', body)
    assert (st1, st2) == (201, 200) and r2['replayed'] and r1['appointment'] == r2['appointment'] and data.read_bytes() == raw
    st, r = call(base, '/api/appointments', dict(body, time='10:00'))
    assert st == 422 and r['code'] == 'request_reused' and data.read_bytes() == raw
    st, r = call(base, '/api/requests/rid-0001-aaaa')
    assert st == 200 and r['status'] == 'applied' and r['appointment'] == r1['appointment']
    assert call(base, '/api/requests/rid-yok-00000')[0] == 404 and call(base, '/api/requests/x')[0] == 422
    st, r = call(base, '/api/appointments', dict(body, request_id='rid-0002-bbbb'))           # çakışma: ret kimlikle kaydedilir
    assert st == 409
    only_request_added(raw, data.read_bytes(), 'rid-0002-bbbb')                              # kimlikli ret: yalnız requests değişir
    for bad in ('appointments', 'next'):                                                    # negatif kontrol: ret randevuya veya sayaca dokunursa yakalanır
        broken = json.loads(data.read_bytes()); broken[bad] = broken[bad][:-1] if bad == 'appointments' else broken[bad] + 1
        try:
            only_request_added(raw, json.dumps(broken).encode(), 'rid-0002-bbbb')
        except AssertionError:
            continue
        raise RuntimeError('yalnız-requests kontrolü yakalamadı: ' + bad)
    raw = data.read_bytes()
    st, r2 = call(base, '/api/appointments', dict(body, request_id='rid-0002-bbbb'))          # aynı reddin tekrarı hiçbir şey yazmaz
    assert st == 409 and data.read_bytes() == raw
    no_id = {k: v for k, v in body.items() if k != 'request_id'}
    st, r3 = call(base, '/api/appointments', dict(no_id, customer='Kimliksiz'))               # kimliksiz ret: dosya bayt bayt aynı
    assert st == 409 and data.read_bytes() == raw
    st, v = call(base, '/api/requests/rid-0002-bbbb')
    assert st == 200 and v['status'] == 'rejected' and v['code'] == 'conflict' and v['conflict'] == r['conflict']
    # Geç gelen kopya: engel kalksa bile reddedilmiş istek sonradan uygulanmaz
    stored = json.loads(data.read_text())                                                   # test hazırlığı: engeli kaldır
    stored['appointments'] = [a for a in stored['appointments'] if a['id'] != r['conflict']]
    data.write_text(json.dumps(stored, ensure_ascii=False))
    st, again = call(base, '/api/appointments', dict(body, request_id='rid-0002-bbbb'))
    assert st == 409 and again['code'] == 'conflict' and appointments_of(data)[1] == stored['appointments']
    raw = data.read_bytes()
    assert call(base, '/api/appointments', dict(body, request_id='bad id!'))[0] == 422
    results = []                                                                             # aynı kimlikle 10 eşzamanlı tekrar
    same = dict(body, request_id='rid-0003-cccc', time='12:00')
    threads = [threading.Thread(target=lambda: results.append(call(base, '/api/appointments', same))) for _ in range(10)]
    [t.start() for t in threads]; [t.join() for t in threads]
    assert sorted(s for s, _ in results) == [200] * 9 + [201] and len({r['appointment']['id'] for _, r in results}) == 1
    assert len([a for a in json.loads(data.read_text())['appointments'] if a['time'] == '12:00' and a['staff'] == 'deniz']) == 1
print('tekrar koruması: aynı kimlik tek kayıt, farklı içerik reddi, salt okunur doğrulama, kimlikli ret yalnız requests alanına ret kaydı ekler (randevu ve sayaç aynı; 2 negatif kontrol), kimliksiz ret ve aynı reddin tekrarı dosyayı bayt bayt aynı bırakır, geç kopya da reddedilir, 10 eşzamanlı tekrar tek kayıt geçti')


# --- 9. Belirsiz yazma sonucu · değiştirme (v1.2, PR #6 incelemesi) · 390 ve 1366 ---
def uncertain_edit(width):
    with running() as (base, data), sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        ctx = dict(viewport=dict(width=width, height=900 if width > 400 else 844), locale='tr-TR')
        if width < 400:
            ctx.update(is_mobile=True, has_touch=True)
        page = browser.new_context(**ctx).new_page()
        page.set_default_timeout(5000)
        posts = []
        page.on('request', lambda r: posts.append(r.post_data) if r.method == 'POST' and '/reschedule' in r.url else None)
        rec = lambda i: next(a for a in json.loads(data.read_text())['appointments'] if a['id'] == i)
        msg, emsg = page.locator('#message'), page.locator('#editMessage')
        page.goto(base + '/')
        expect(page.locator('button[data-edit]')).to_have_count(3)

        # A · Taşıma başarılı, sonraki liste yenilemesi kesiliyor: yeni saat gösterilir, yenileme ayrı bildirilir
        page.route('**/api/state', lambda route: route.abort())
        edit(page, 'A-001', '2027-01-11', '12:00')
        expect(page.locator('#edit')).to_be_hidden()
        expect(msg).to_have_attribute('data-kind', 'ok')
        expect(msg).to_have_text('Randevu taşındı: Elif Şahin · Ayşe Kaya · Saç boyama · 11.01.2027 12.00–13.30')
        expect(page.locator('#sync')).to_be_visible()
        expect(page.locator('[data-staff=ayse] li[data-id="A-001"]')).to_contain_text('12.00–13.30')
        assert rec('A-001')['time'] == '12:00' and len(posts) == 1
        assert 'değişmedi' not in page.locator('body').inner_text()
        check_labels(page)
        page.unroute('**/api/state'); page.click('#syncRetry'); expect(page.locator('#sync')).to_be_hidden()

        # B · Sunucu taşıdı, yanıt kayboldu: eski saat iddiası yok, salt okunur doğrulanır, ikinci yazma yok
        def lost(route):
            route.fetch()
            route.abort('connectionreset')
        page.route('**/reschedule', lost)
        n = len(posts)
        edit(page, 'A-002', '2027-01-11', '15:00')
        expect(msg).to_have_attribute('data-kind', 'ok')
        expect(msg).to_have_text('Randevu taşındı (yanıt kaybolmuştu, kayıt sunucudan doğrulandı): Can Öztürk · Mert Demir · Saç kesimi · 11.01.2027 15.00–15.30')
        assert rec('A-002')['time'] == '15:00' and len(posts) == n + 1

        # C · Yanıt kayboldu ve doğrulama kesildi: belirsiz bildirilir; aynı değerlerle tekrar aynı kimlikle, iki kez uygulanmaz
        page.route('**/api/requests/**', lambda route: route.abort())
        n = len(posts)
        edit(page, 'A-003', '2027-01-11', '16:30')
        expect(emsg).to_have_attribute('data-kind', 'unknown')
        expect(emsg).to_contain_text('Sonuç doğrulanamadı')
        expect(page.locator('#editCheck')).to_be_visible()
        expect(page.locator('#editSummary')).to_contain_text('Son bilinen: Selin Yıldız')   # belirsizken 'şu an' denmez
        assert 'eski saatinde kaldı' not in page.locator('body').inner_text() and 'değişmedi' not in emsg.inner_text()
        assert rec('A-003')['time'] == '16:30' and len(posts) == n + 1
        check_labels(page)
        page.unroute('**/reschedule')
        page.click('#save')                                   # aynı değerler: aynı istek kimliği
        expect(msg).to_have_text('Bu değişiklik zaten kaydedilmişti: Selin Yıldız · Ayşe Kaya · Saç kesimi · 11.01.2027 16.30–17.00')
        assert len(posts) == n + 2 and json.loads(posts[-1])['request_id'] == json.loads(posts[-2])['request_id']
        assert rec('A-003')['time'] == '16:30'
        page.unroute('**/api/requests/**')

        # D · İstek sunucuya ulaşmadı: 404 'henüz sonuç yok'tur; kesin ret ve 'eski saatte kaldı' gösterilmez
        page.route('**/reschedule', lambda route: route.abort())
        before = data.read_bytes(); n = len(posts)
        edit(page, 'A-003', '2027-01-11', '17:00')
        expect(emsg).to_have_attribute('data-kind', 'unknown')
        expect(emsg).to_contain_text('Henüz doğrulanamadı')
        expect(page.locator('#editSummary')).to_contain_text('Son bilinen: Selin Yıldız')
        assert 'kaydedilmedi' not in emsg.inner_text()
        expect(page.locator('#editCheck')).to_be_visible(); expect(page.locator('#editResend')).to_be_visible()
        assert data.read_bytes() == before
        page.unroute('**/reschedule')
        page.click('#editCheck')                               # hâlâ sonuç yok: belirsiz, POST yok
        expect(emsg).to_contain_text('Henüz doğrulanamadı')
        assert len(posts) == n + 1
        page.click('#editResend')
        expect(msg).to_have_text('Randevu taşındı: Selin Yıldız · Ayşe Kaya · Saç kesimi · 11.01.2027 17.00–17.30')
        assert rec('A-003')['time'] == '17:00' and len(posts) == n + 2
        assert json.loads(posts[-1])['request_id'] == json.loads(posts[-2])['request_id']

        # E · Kesin çakışma reddi: randevu eski yerinde kalır, ret mesajı liste yenilenemese de korunur
        page.route('**/api/state', lambda route: route.abort())
        before = data.read_bytes()
        edit(page, 'A-003', '2027-01-11', '12:30')
        edit_error(page, 'Bu saat dolu: Ayşe Kaya · 11.01.2027 · 12.00–13.30. Randevu eski saatinde kaldı.')
        expect(page.locator('#sync')).to_be_visible()
        only_request_added(before, data.read_bytes(), json.loads(posts[-1])['request_id'])   # kimlikli ret: yalnız requests
        assert rec('A-003')['time'] == '17:00'
        page.unroute('**/api/state')
        # F · Bayat ekran reddi korunur: kayıt başka yerde değişir, bu ekrandan gönderilen eski bilgi ezilmez
        page.click('#cancel')
        call(base, '/api/appointments/A-003/reschedule', dict(date='2027-01-11', time='09:00', **{'from': dict(date='2027-01-11', time='17:00')}))
        before = appointments_of(data)
        edit(page, 'A-003', '2027-01-11', '17:30')
        edit_error(page, 'başka bir yerde değişti')
        expect(page.locator('#editSummary')).to_contain_text('09.00–09.30')
        assert appointments_of(data) == before and rec('A-003')['time'] == '09:00'
        page.click('#cancel')
        # G · Geciken taşıma (negatif kontrol): sunucu işleyiciye girdi ama kilitten önce bekliyor, bağlantı kesildi.
        # Doğrulama 404, liste yenilenir; sonra taşıma uygulanır. Kesin ret kalmamalı, özet 'Son bilinen', kontrol tek POST ile doğrular.
        n = len(posts)
        with delayed_write('reschedule') as hold:
            page.route('**/reschedule', hold.forward(base))
            edit(page, 'A-002', '2027-01-11', '11:00')
            expect(emsg).to_have_attribute('data-kind', 'unknown')
            expect(emsg).to_contain_text('Henüz doğrulanamadı')
            expect(page.locator('#editSummary')).to_contain_text('Son bilinen: Can Öztürk')
            expect(page.locator('#sync')).to_be_hidden()
            assert rec('A-002')['time'] == '15:00' and hold.entered.is_set()
            hold.release()
            assert rec('A-002')['time'] == '11:00'                              # ilk taşıma şimdi uygulandı
            assert 'kaydedilmedi' not in emsg.inner_text() and 'eski saatinde kaldı' not in emsg.inner_text()
            expect(page.locator('#editSummary')).to_contain_text('Son bilinen')
            page.unroute('**/reschedule')
        page.click('#editCheck')
        expect(msg).to_have_text('Randevu taşındı (yanıt kaybolmuştu, kayıt sunucudan doğrulandı): Can Öztürk · Mert Demir · Saç kesimi · 11.01.2027 11.00–11.30')
        assert len(posts) == n + 1
        check_labels(page)
        # H · Geciken taşıma sonunda kesin reddedilir (başka bir istek araya girer): kontrol reddi kesin gösterir
        n = len(posts)
        with delayed_write('reschedule') as hold:
            page.route('**/reschedule', hold.forward(base))
            edit(page, 'A-002', '2027-01-11', '13:00')
            expect(emsg).to_contain_text('Henüz doğrulanamadı')
            page.unroute('**/reschedule')
            assert call(base, '/api/appointments', dict(customer='Araya Giren', staff='mert', service='kesim', date='2027-01-11', time='13:00'))[0] == 201
            hold.release()
        before = appointments_of(data)
        page.click('#editCheck')
        expect(emsg).to_have_attribute('data-kind', 'error')
        expect(emsg).to_have_text('Bu saat dolu: Mert Demir · 11.01.2027 · 13.00–13.30. Randevu eski saatinde kaldı.')
        assert appointments_of(data) == before and rec('A-002')['time'] == '11:00' and len(posts) == n + 1
        # I · İlk sonuç ≠ güncel kayıt (inceleme akışı): taşıma geciker, erken kontrol 404, taşıma uygulanır,
        # ikinci istemci başka kimlikle yeniden taşır. Kontrol ilk sonucu (14.00) ve güncel programı (16.00) ayrı göstermeli.
        assert rec('A-001')['time'] == '12:00'
        n = len(posts)
        with delayed_write('reschedule') as hold:
            page.route('**/reschedule', hold.forward(base))
            edit(page, 'A-001', '2027-01-11', '14:00')
            expect(emsg).to_contain_text('Henüz doğrulanamadı')
            hold.release()
            page.unroute('**/reschedule')
        assert rec('A-001')['time'] == '14:00'
        assert call(base, '/api/appointments/A-001/reschedule', dict(request_id='ikinci-istemci-1', date='2027-01-11', time='16:00', **{'from': dict(date='2027-01-11', time='14:00')}))[0] == 200
        page.click('#editCheck')
        expect(msg).to_have_text('Randevu taşındı (yanıt kaybolmuştu, kayıt sunucudan doğrulandı): Elif Şahin · Ayşe Kaya · Saç boyama · 11.01.2027 14.00–15.30 Güncel programda: 11.01.2027 16.00–17.30 (sonradan başka bir değişiklik uygulandı).')
        expect(page.locator('[data-staff=ayse] li[data-id="A-001"]')).to_contain_text('16.00–17.30')   # program geriye sarılmaz
        assert rec('A-001')['time'] == '16:00' and len(posts) == n + 1
        check_labels(page)
        # J · Aynı kimlikle tekrar: geçmiş sonucu yeniden uygulamaz, programı geri sarmaz
        n = len(posts)
        with delayed_write('reschedule') as hold:
            page.route('**/reschedule', hold.forward(base))
            edit(page, 'A-001', '2027-01-11', '10:00')
            expect(emsg).to_contain_text('Henüz doğrulanamadı')
            hold.release()
            page.unroute('**/reschedule')
        assert call(base, '/api/appointments/A-001/reschedule', dict(request_id='ikinci-istemci-2', date='2027-01-11', time='12:00', **{'from': dict(date='2027-01-11', time='10:00')}))[0] == 200
        before = data.read_bytes()
        page.click('#editResend')
        expect(msg).to_have_text('Bu değişiklik zaten kaydedilmişti: Elif Şahin · Ayşe Kaya · Saç boyama · 11.01.2027 10.00–11.30 Güncel programda: 11.01.2027 12.00–13.30 (sonradan başka bir değişiklik uygulandı).')
        expect(page.locator('[data-staff=ayse] li[data-id="A-001"]')).to_contain_text('12.00–13.30')
        assert data.read_bytes() == before and rec('A-001')['time'] == '12:00' and len(posts) == n + 2
        assert json.loads(posts[-1])['request_id'] == json.loads(posts[-2])['request_id']
        # K · Oluşturma ardından taşıma: geciken oluşturma uygulanır, başka istemci yeni randevuyu taşır, kontrol ikisini ayırır
        with delayed_write('create') as hold:
            page.route('**/api/appointments', hold.forward(base))
            fill(page, 'Kaan Öz', 'deniz', 'kesim', '15:00')
            expect(msg).to_contain_text('Henüz doğrulanamadı')
            hold.release()
            page.unroute('**/api/appointments')
        kaan = next(a for a in json.loads(data.read_text())['appointments'] if a['customer'] == 'Kaan Öz')
        assert call(base, f"/api/appointments/{kaan['id']}/reschedule", dict(request_id='ikinci-istemci-3', date='2027-01-11', time='16:00', **{'from': dict(date='2027-01-11', time='15:00')}))[0] == 200
        page.click('#check')
        expect(msg).to_have_text('Randevu kaydedildi (yanıt kaybolmuştu, kayıt sunucudan doğrulandı): Kaan Öz · Deniz Aydın · 15.00–15.30 Güncel programda: 11.01.2027 16.00–16.30 (sonradan başka bir değişiklik uygulandı).')
        expect(page.locator(f'[data-staff=deniz] li[data-id="{kaan["id"]}"]')).to_contain_text('16.00–16.30')
        assert len([a for a in json.loads(data.read_text())['appointments'] if a['customer'] == 'Kaan Öz']) == 1
        # L · Önceki sürümün kaydı, oluşturma + kontrol: ilk sonuç saklanmamış; uydurulmaz, güncel kayıt ayrıca gösterilir
        with delayed_write('create') as hold:
            page.route('**/api/appointments', hold.forward(base))
            fill(page, 'Lale Su', 'deniz', 'kesim', '17:00')
            expect(msg).to_contain_text('Henüz doğrulanamadı')
            hold.release()
            page.unroute('**/api/appointments')
        stored = json.loads(data.read_text())
        lale = next(a for a in stored['appointments'] if a['customer'] == 'Lale Su')
        lale_rid = next(k for k, v in stored['requests'].items() if v.get('appointment') == lale['id'] and v['kind'] == 'create')
        as_previous_version(data, lale_rid)
        assert call(base, f"/api/appointments/{lale['id']}/reschedule", dict(request_id='ikinci-istemci-4', date='2027-01-11', time='17:30', **{'from': dict(date='2027-01-11', time='17:00')}))[0] == 200
        before = data.read_bytes()
        page.click('#check')
        expect(msg).to_have_text('Randevu kaydedilmiş (yanıt kaybolmuştu, kayıt sunucudan doğrulandı). İlk işlemin ayrıntısı bu kayıtta saklanmamış. Güncel programda: Lale Su · Deniz Aydın · Saç kesimi · 11.01.2027 17.30–18.00.')
        expect(page.locator(f'[data-staff=deniz] li[data-id="{lale["id"]}"]')).to_contain_text('17.30–18.00')
        assert data.read_bytes() == before                                     # kontrol yazmaz
        assert '17.00–17.30' not in msg.inner_text()                           # ilk sonuç uydurulmaz
        # M · Önceki sürümün kaydı, taşıma + aynı kimlikle tekrar: yeniden uygulanmaz, program geri sarılmaz
        assert rec('A-001')['time'] == '12:00'
        n = len(posts)
        with delayed_write('reschedule') as hold:
            page.route('**/reschedule', hold.forward(base))
            edit(page, 'A-001', '2027-01-11', '14:00')
            expect(emsg).to_contain_text('Henüz doğrulanamadı')
            hold.release()
            page.unroute('**/reschedule')
        as_previous_version(data, json.loads(posts[-1])['request_id'])
        assert call(base, '/api/appointments/A-001/reschedule', dict(request_id='ikinci-istemci-5', date='2027-01-11', time='16:00', **{'from': dict(date='2027-01-11', time='14:00')}))[0] == 200
        before = data.read_bytes()
        page.click('#editResend')
        expect(msg).to_have_text('Bu değişiklik zaten uygulanmıştı, yeniden uygulanmadı. İlk işlemin ayrıntısı bu kayıtta saklanmamış. Güncel programda: Elif Şahin · Ayşe Kaya · Saç boyama · 11.01.2027 16.00–17.30.')
        expect(page.locator('[data-staff=ayse] li[data-id="A-001"]')).to_contain_text('16.00–17.30')
        assert data.read_bytes() == before and rec('A-001')['time'] == '16:00' and len(posts) == n + 2
        assert '14.00–15.30' not in msg.inner_text()
        check_labels(page)
        assert schedule.consistent(json.loads(data.read_text())['appointments'])
        browser.close()


failures = {}
for width in (390, 1366):
    try:
        uncertain_edit(width)
    except Exception as e:
        failures[width] = f'{type(e).__name__}: {" | ".join(l for l in str(e).splitlines() if "Expected" in l or "Actual" in l or "Received" in l)[:600] or str(e).splitlines()[0][:300]}'
for width, error in failures.items():
    print(f'belirsiz değiştirme {width} px BAŞARISIZ · {error}')
assert not failures, 'belirsiz değiştirme senaryoları başarısız'
print('belirsiz değiştirme: 390 ve 1366 px · başarılı taşıma + kesik yenileme, taşıma sonrası kayıp yanıt, kayıp yanıt + kesik doğrulama ve aynı kimlikle tekrar, ulaşmayan istek (belirsiz kalır), kesin çakışma + kesik yenileme, bayat ekran, geciken taşıma (negatif kontrol), geciken ret, ilk sonuç ile güncel programın ayrımı (kontrol, aynı kimlikle tekrar, oluşturma ardından taşıma), önceki sürümün kaydında ilk sonuç uydurulmaz (oluşturma+kontrol, taşıma+tekrar) geçti')


# --- 10. Değiştirmede tekrar koruması (sunucu) ---
with running() as (base, data):
    A1 = dict(date='2027-01-11', time='10:00')
    body = dict(request_id='mv-0001-aaaa', date='2027-01-11', time='12:00', **{'from': A1})
    st1, r1 = call(base, '/api/appointments/A-001/reschedule', body)
    raw = data.read_bytes()
    st2, r2 = call(base, '/api/appointments/A-001/reschedule', body)            # 'from' artık bayat, ama aynı istek: tekrar sayılır
    assert (st1, st2) == (200, 200) and not r1['replayed'] and r2['replayed'] and r2['appointment']['time'] == '12:00' and data.read_bytes() == raw
    st, r = call(base, '/api/appointments/A-002/reschedule', dict(body, **{'from': dict(date='2027-01-11', time='10:00')}))
    assert st == 422 and r['code'] == 'request_reused' and data.read_bytes() == raw   # aynı kimlik başka randevu için
    assert call(base, '/api/requests/mv-0001-aaaa')[1]['kind'] == 'reschedule'
    st, r = call(base, '/api/appointments/A-001/reschedule', dict(request_id='mv-0002-bbbb', date='2027-01-11', time='14:00', **{'from': dict(date='2027-01-11', time='12:00')}))
    assert st == 409 and r['code'] == 'conflict'
    only_request_added(raw, data.read_bytes(), 'mv-0002-bbbb')                              # kimlikli ret: yalnız requests
    st, v = call(base, '/api/requests/mv-0002-bbbb')
    assert st == 200 and v['status'] == 'rejected' and v['kind'] == 'reschedule' and v['code'] == 'conflict'
    st, again = call(base, '/api/appointments/A-001/reschedule', dict(request_id='mv-0002-bbbb', date='2027-01-11', time='14:00', **{'from': dict(date='2027-01-11', time='12:00')}))
    assert st == 409 and again['code'] == 'conflict'                         # geç kopya aynı reddi alır
    # İlk sonuç saklanır: randevu sonradan başka kimlikle taşınınca tekrar ve doğrulama ilk sonucu ve güncel kaydı ayrı döner
    st, r4 = call(base, '/api/appointments/A-001/reschedule', dict(request_id='mv-0004-dddd', date='2027-01-11', time='16:00', **{'from': dict(date='2027-01-11', time='12:00')}))
    assert st == 200 and r4['appointment']['time'] == '16:00'
    raw = data.read_bytes()
    st, again = call(base, '/api/appointments/A-001/reschedule', body)                        # mv-0001 tekrarı
    assert st == 200 and again['replayed'] and again['appointment']['time'] == '12:00' and again['current']['time'] == '16:00'
    assert data.read_bytes() == raw                                                          # geri sarma yok
    st, v = call(base, '/api/requests/mv-0001-aaaa')
    assert st == 200 and v['appointment']['time'] == '12:00' and v['current']['time'] == '16:00'
    st, made = call(base, '/api/appointments', dict(request_id='mk-0001-aaaa', customer='Sonra Taşınan', staff='deniz', service='kesim', date='2027-01-11', time='09:00'))
    assert st == 201 and call(base, f"/api/appointments/{made['appointment']['id']}/reschedule", dict(request_id='mk-0002-bbbb', date='2027-01-11', time='09:30', **{'from': dict(date='2027-01-11', time='09:00')}))[0] == 200
    st, v = call(base, '/api/requests/mk-0001-aaaa')
    assert v['appointment']['time'] == '09:00' and v['current']['time'] == '09:30'
    st, again = call(base, '/api/appointments', dict(request_id='mk-0001-aaaa', customer='Sonra Taşınan', staff='deniz', service='kesim', date='2027-01-11', time='09:00'))
    assert st == 200 and again['appointment']['time'] == '09:00' and again['current']['time'] == '09:30'
    # Önceki sürümün kayıtları: #5 biçimi (status var, ilk sonuç yok) ve daha eski biçim (status de yok)
    prev = []
    for k, (rid, drop) in enumerate([('eski-0001-aaaa', False), ('eski-0002-bbbb', True)]):
        body_c = dict(request_id=rid, customer=f'Eski Kayıt {k}', staff='mert', service='kesim', date='2027-01-13', time=f'1{k}:00')
        st, made = call(base, '/api/appointments', body_c)
        assert st == 201
        as_previous_version(data, rid, drop_status=drop)
        assert call(base, f"/api/appointments/{made['appointment']['id']}/reschedule", dict(request_id=f'sonra-000{k}-xx', date='2027-01-13', time=f'1{k + 5}:00', **{'from': dict(date='2027-01-13', time=f'1{k}:00')}))[0] == 200
        prev.append((rid, body_c, f'1{k + 5}:00'))
    raw = data.read_bytes()
    for rid, body_c, now in prev:
        st, v = call(base, '/api/requests/' + rid)
        assert st == 200 and v['status'] == 'applied' and v['appointment'] is None and v['result_known'] is False and v['current']['time'] == now, v
        st, again = call(base, '/api/appointments', body_c)
        assert st == 200 and again['replayed'] and again['appointment'] is None and again['result_known'] is False and again['current']['time'] == now
        assert data.read_bytes() == raw                                                      # kontrol ve tekrar yazmaz
print('değiştirme tekrar koruması: bayat görünen tekrar ilk sonucu döndürür, kimlik başka randevuda reddedilir, kimlikli ret yalnız requests alanına kaydedilir ve geç kopyası da reddedilir, ilk sonuç ile güncel kayıt ayrı döner (taşıma ve oluşturma ardından taşıma), önceki sürümün iki kayıt biçiminde ilk sonuç uydurulmaz ve tekrar yazmaz geçti')

if capture:
    capture.mkdir(parents=True)
    for name, png in shots.items():
        (capture / f'{name}.png').write_bytes(png)
    print('aday görüntüler:', capture)
