"""Ekransız randevu kuralları. RULE-APT-001 ve INV-APT-001 burada uygulanır.

Saf fonksiyonlar: girdi listesini değiştirmez, yeni liste döndürür. Sunucu ve testler aynı modülü kullanır.
"""
from datetime import date

OPEN, CLOSE, STEP = 9 * 60, 18 * 60, 15          # 09.00–18.00, çeyrek saat adımı
STAFF = {'ayse': 'Ayşe Kaya', 'mert': 'Mert Demir', 'deniz': 'Deniz Aydın'}
SERVICES = {'kesim': ('Saç kesimi', 30), 'sakal': ('Sakal düzeltme', 15), 'boya': ('Saç boyama', 90)}


class Rejected(Exception):
    """Kullanıcıya gösterilecek Türkçe ret nedeni ve makine okunur kod taşır."""
    def __init__(self, code, message, conflict=None):
        super().__init__(message)
        self.code, self.message, self.conflict = code, message, conflict


def minutes(text):
    if not isinstance(text, str) or len(text) != 5 or text[2] != ':' or not (text[:2] + text[3:]).isdigit():
        raise Rejected('time', 'Saat SS:DD biçiminde olmalı.')
    h, m = int(text[:2]), int(text[3:])
    if h > 23 or m > 59:
        raise Rejected('time', 'Saat geçersiz.')
    return h * 60 + m


def day(text):
    try:
        if not isinstance(text, str) or len(text) != 10:
            raise ValueError
        return date.fromisoformat(text).isoformat()
    except ValueError:
        raise Rejected('date', 'Tarih YYYY-AA-GG biçiminde geçerli bir gün olmalı.') from None


def interval(appt):
    start = minutes(appt['time'])
    return start, start + SERVICES[appt['service']][1]


def overlaps(a, b):
    """Aynı personel, aynı gün ve yarı açık aralıklar [başlangıç, bitiş) kesişiyorsa çakışma vardır."""
    if a['staff'] != b['staff'] or a['date'] != b['date']:
        return False
    (s1, e1), (s2, e2) = interval(a), interval(b)
    return s1 < e2 and s2 < e1


def normalize(data):
    """Formdan gelen veriyi doğrular. Kural dışı her girdi Rejected ile reddedilir."""
    if not isinstance(data, dict):
        raise Rejected('input', 'Geçersiz istek.')
    customer = data.get('customer')
    if not isinstance(customer, str) or not customer.strip() or len(customer.strip()) > 60:
        raise Rejected('customer', 'Müşteri adı 1–60 karakter olmalı.')
    if data.get('staff') not in STAFF:
        raise Rejected('staff', 'Personel seçilmeli.')
    if data.get('service') not in SERVICES:
        raise Rejected('service', 'Hizmet seçilmeli.')
    appt = dict(customer=' '.join(customer.split()), staff=data['staff'], service=data['service'],
                date=day(data.get('date')), time=data.get('time'))
    start, end = interval(appt)
    if start % STEP:
        raise Rejected('time', 'Randevular çeyrek saat başlarında başlar.')
    if start < OPEN or end > CLOSE:
        raise Rejected('hours', 'Randevu 09.00 ile 18.00 arasında bitmeli.')
    return appt


def conflict_with(appointments, appt, ignore=None):
    for other in appointments:
        if other['id'] != ignore and overlaps(other, appt):
            return other
    return None


def describe(appt):
    start, end = interval(appt)
    fmt = lambda m: f'{m // 60:02d}.{m % 60:02d}'
    y, m, d = appt['date'].split('-')
    return f"{STAFF[appt['staff']]} · {d}.{m}.{y} · {fmt(start)}–{fmt(end)}"


def create(appointments, data, new_id):
    """RULE-APT-001: aynı personelin örtüşen randevusu varsa reddet. Başarıda yeni liste döner."""
    appt = normalize(data)
    other = conflict_with(appointments, appt)
    if other:
        raise Rejected('conflict', 'Bu saat dolu: ' + describe(other) + '. Başka saat veya personel seç.', other['id'])
    return appointments + [dict(appt, id=new_id)], dict(appt, id=new_id)


def consistent(appointments):
    """INV-APT-001: kayıtlı listede aynı personelin örtüşen iki randevusu yoktur."""
    return all(not overlaps(a, b) for i, a in enumerate(appointments) for b in appointments[i + 1:])


def reschedule(appointments, appt_id, changes):
    """RULE-APT-002: yalnız tarih ve saat değişir; kendi eski aralığı dışında RULE-APT-001 korunur.

    changes: {'date', 'time', 'from': {'date', 'time'}}. 'from' istemcinin gördüğü değerdir; kayıt
    bu arada değiştiyse işlem reddedilir. Başarıda yeni liste döner; girdi listesi hiçbir durumda değişmez.
    """
    if not isinstance(changes, dict) or set(changes) - {'date', 'time', 'from'}:
        raise Rejected('input', 'Yalnız tarih ve saat değiştirilebilir.')
    current = next((a for a in appointments if a['id'] == appt_id), None)
    if current is None:
        raise Rejected('not_found', 'Randevu bulunamadı. Liste yenilendi.')
    seen = changes.get('from')
    if not isinstance(seen, dict) or (seen.get('date'), seen.get('time')) != (current['date'], current['time']):
        raise Rejected('stale', 'Bu randevu başka bir yerde değişti: ' + describe(current) + '. Güncel saati kontrol edip yeniden dene.', current['id'])
    moved = normalize(dict(current, date=changes.get('date', current['date']), time=changes.get('time', current['time'])))
    if (moved['date'], moved['time']) == (current['date'], current['time']):
        raise Rejected('unchanged', 'Tarih veya saat değişmedi.')
    other = conflict_with(appointments, moved, ignore=appt_id)
    if other:
        raise Rejected('conflict', 'Bu saat dolu: ' + describe(other) + '. Randevu eski saatinde kaldı.', other['id'])
    updated = dict(moved, id=appt_id)
    return [updated if a['id'] == appt_id else a for a in appointments], updated
