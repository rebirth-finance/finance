"""Yerel randevu sunucusu. Yalnız Python standart kütüphanesi.

python3 examples/randevu/server.py [--port 8765] [--host 127.0.0.1] [--data /tmp/randevu.json]

Masaüstü ve telefon aynı sunucuya bağlanınca çakışma denetimi tek yerde yapılır (INV-APT-001).
Veri dosyası varsayılan olarak depo dışında, geçici dizinde tutulur. Sentetik örnek verisiyle başlar.
"""
import argparse, hashlib, json, os, re, tempfile, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import schedule

HERE = Path(__file__).resolve().parent
SEED = [
    dict(id='A-001', customer='Elif Şahin', staff='ayse', service='boya', date='2027-01-11', time='10:00'),
    dict(id='A-002', customer='Can Öztürk', staff='mert', service='kesim', date='2027-01-11', time='10:00'),
    dict(id='A-003', customer='Selin Yıldız', staff='ayse', service='kesim', date='2027-01-11', time='14:30'),
]


REQUEST_ID = re.compile(r'[A-Za-z0-9-]{8,64}')


def request_key(payload):
    """İstemcinin ürettiği istek kimliğini ayırır. Kimlik yoksa tekrar koruması yoktur."""
    if not isinstance(payload, dict) or 'request_id' not in payload:
        return None, payload
    rid = payload['request_id']
    if not isinstance(rid, str) or not REQUEST_ID.fullmatch(rid):
        raise schedule.Rejected('input', 'Geçersiz istek kimliği.')
    rest = {k: v for k, v in payload.items() if k != 'request_id'}
    return rid, rest


def fingerprint(kind, target, payload):
    return hashlib.sha256(json.dumps([kind, target, payload], sort_keys=True, ensure_ascii=False).encode()).hexdigest()


class Store:
    """Tek kilit altında oku-denetle-yaz. Başarısız işlem dosyayı değiştirmez.

    Uygulanan her yazma, istemcinin istek kimliğiyle kaydedilir. Aynı kimlikle gelen tekrar ikinci kez yazmaz,
    ilk sonucu döndürür. Böylece yanıtı kaybolan istek güvenle doğrulanır veya yeniden gönderilir.
    """
    def __init__(self, path):
        self.path, self.lock = Path(path), threading.Lock()
        if not self.path.exists():
            self._write(dict(next=4, appointments=SEED))

    def _read(self):
        return json.loads(self.path.read_text(encoding='utf8'))

    def _write(self, data):
        tmp = self.path.with_suffix('.tmp')
        tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf8')
        os.replace(tmp, self.path)

    def snapshot(self):
        with self.lock:
            return self._read()['appointments']

    def _replay(self, data, rid, kind, target, payload):
        """Her istek kimliği tam bir kez sonuçlanır (RULE-APT-003).

        Daha önce uygulandıysa (True, randevu) döner. Daha önce kesin reddedildiyse aynı reddi yeniden verir;
        böylece geciken bir kopya, reddedilmiş bir isteği sonradan uygulayamaz. Farklı içerikle kullanılırsa reddeder.
        """
        done = data.get('requests', {}).get(rid) if rid else None
        if not done:
            return False, None
        if done['fingerprint'] != fingerprint(kind, target, payload):
            raise schedule.Rejected('request_reused', 'Bu istek kimliği başka bir işlem için kullanılmış.')
        if done.get('status') == 'rejected':
            raise schedule.Rejected(done['code'], done['message'], done.get('conflict'))
        return True, self._result(data, done)

    @staticmethod
    def _result(data, done):
        """İlk işlemin sonucu (uygulandığı andaki kayıt) ve randevunun güncel hâli ayrı döner.

        Önceki sürümün yazdığı kayıtlarda ilk sonucun anlık görüntüsü yoktur. Bu durumda ilk sonuç uydurulmaz:
        result None ve result_known False döner; işlemin uygulandığı bilinir, güncel kayıt ayrıca verilir.
        """
        current = next((a for a in data['appointments'] if a['id'] == done['appointment']), None)
        if 'result' in done:
            return dict(result=done['result'], current=current, result_known=True)
        return dict(result=None, current=current, result_known=False)

    def _remember(self, data, rid, kind, target, payload, appt):
        if rid:
            data.setdefault('requests', {})[rid] = dict(status='applied', kind=kind, appointment=appt['id'], result=dict(appt),
                                                        fingerprint=fingerprint(kind, target, payload))

    def _settle(self, data, rid, kind, target, payload, apply):
        """Kuralı uygular. Kesin ret, istek kimliğiyle birlikte kaydedilir; randevu listesi değişmez."""
        try:
            return apply()
        except schedule.Rejected as e:
            if rid:
                data.setdefault('requests', {})[rid] = dict(status='rejected', kind=kind, code=e.code, message=e.message,
                                                            conflict=e.conflict, fingerprint=fingerprint(kind, target, payload))
                self._write(data)
            raise

    def create(self, body):
        rid, payload = request_key(body)
        with self.lock:
            data = self._read()
            replayed, outcome = self._replay(data, rid, 'create', None, payload)
            if replayed:
                return outcome, True
            new_id = f"A-{data['next']:03d}"
            appointments, appt = self._settle(data, rid, 'create', None, payload,
                                              lambda: schedule.create(data['appointments'], payload, new_id))
            assert schedule.consistent(appointments)
            data.update(next=data['next'] + 1, appointments=appointments)
            self._remember(data, rid, 'create', None, payload, appt)
            self._write(data)
            return dict(result=appt, current=appt, result_known=True), False

    def request(self, rid):
        """Salt okunur. Uygulandıysa randevunun güncel hâlini, kesin reddedildiyse nedenini döner.

        None, sorgu anında bu kimlikle sonuçlanmış bir istek olmadığını gösterir; istek gecikmiş olabilir.
        """
        if not REQUEST_ID.fullmatch(rid or ''):
            raise schedule.Rejected('input', 'Geçersiz istek kimliği.')
        with self.lock:
            data = self._read()
            done = data.get('requests', {}).get(rid)
            if not done:
                return None
            if done.get('status') == 'rejected':
                return dict(status='rejected', kind=done['kind'], code=done['code'], message=done['message'], conflict=done.get('conflict'))
            outcome = self._result(data, done)
            return dict(status='applied', kind=done['kind'], appointment=outcome['result'], current=outcome['current'], result_known=outcome['result_known'])

    def reschedule(self, appt_id, body):
        """RULE-APT-002. Aynı istek kimliğiyle tekrar ikinci kez taşımaz, ilk sonucu döndürür; ret de kimlikle kaydedilir (RULE-APT-003)."""
        rid, payload = request_key(body)
        with self.lock:
            data = self._read()
            replayed, outcome = self._replay(data, rid, 'reschedule', appt_id, payload)
            if replayed:
                return outcome, True
            appointments, appt = self._settle(data, rid, 'reschedule', appt_id, payload,
                                              lambda: schedule.reschedule(data['appointments'], appt_id, payload))
            assert schedule.consistent(appointments)
            data['appointments'] = appointments
            self._remember(data, rid, 'reschedule', appt_id, payload, appt)
            self._write(data)
            return dict(result=appt, current=appt, result_known=True), False

    def reset(self):
        with self.lock:
            self._write(dict(next=4, appointments=SEED))


def handler(store):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send(self, status, body, kind='application/json; charset=utf-8'):
            raw = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header('Content-Type', kind)
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(raw)

        def body(self):
            size = int(self.headers.get('Content-Length') or 0)
            if size > 10_000:
                raise schedule.Rejected('input', 'İstek çok büyük.')
            try:
                return json.loads(self.rfile.read(size) or b'null')
            except ValueError:
                raise schedule.Rejected('input', 'Geçersiz istek.') from None

        def do_GET(self):
            if self.path in ('/', '/index.html'):
                return self.send(200, (HERE / 'index.html').read_bytes(), 'text/html; charset=utf-8')
            if self.path.startswith('/api/requests/'):
                try:
                    found = store.request(self.path[len('/api/requests/'):])
                except schedule.Rejected as e:
                    return self.send(422, dict(code=e.code, message=e.message))
                return self.send(200, found) if found else self.send(404, dict(status='pending', message='Bu istek sorgu anında sonuçlanmamış; gecikmiş olabilir.'))
            if self.path == '/api/state':
                return self.send(200, dict(
                    staff=schedule.STAFF, services={k: dict(name=n, minutes=m) for k, (n, m) in schedule.SERVICES.items()},
                    hours=dict(open=schedule.OPEN, close=schedule.CLOSE, step=schedule.STEP),
                    appointments=store.snapshot()))
            self.send(404, dict(code='not_found', message='Bulunamadı.'))

        def do_POST(self):
            try:
                if self.path == '/api/appointments':
                    outcome, replayed = store.create(self.body())
                    return self.send(200 if replayed else 201, dict(appointment=outcome['result'], current=outcome['current'], result_known=outcome['result_known'], replayed=replayed))
                parts = self.path.split('/')
                if len(parts) == 5 and parts[:3] == ['', 'api', 'appointments'] and parts[4] == 'reschedule':
                    outcome, replayed = store.reschedule(parts[3], self.body())
                    return self.send(200, dict(appointment=outcome['result'], current=outcome['current'], result_known=outcome['result_known'], replayed=replayed))
                if self.path == '/api/reset':
                    store.reset()
                    return self.send(200, dict(ok=True))
                self.send(404, dict(code='not_found', message='Bulunamadı.'))
            except schedule.Rejected as e:
                self.send({'conflict': 409, 'stale': 409, 'not_found': 404}.get(e.code, 422), dict(code=e.code, message=e.message, conflict=e.conflict))
    return Handler


def serve(port=8765, host='127.0.0.1', data=None):
    data = data or Path(tempfile.gettempdir()) / 'randevu-ornek.json'
    server = ThreadingHTTPServer((host, port), handler(Store(data)))
    return server


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--port', type=int, default=8765)
    p.add_argument('--host', default='127.0.0.1')
    p.add_argument('--data')
    a = p.parse_args()
    s = serve(a.port, a.host, a.data)
    print(f'Randevu örneği: http://{a.host}:{s.server_address[1]}/  · veri: {a.data or Path(tempfile.gettempdir()) / "randevu-ornek.json"}')
    s.serve_forever()
