"""Yerel randevu sunucusu. Yalnız Python standart kütüphanesi.

python3 examples/randevu/server.py [--port 8765] [--host 127.0.0.1] [--data /tmp/randevu.json]

Masaüstü ve telefon aynı sunucuya bağlanınca çakışma denetimi tek yerde yapılır (INV-APT-001).
Veri dosyası varsayılan olarak depo dışında, geçici dizinde tutulur. Sentetik örnek verisiyle başlar.
"""
import argparse, json, os, tempfile, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import schedule

HERE = Path(__file__).resolve().parent
SEED = [
    dict(id='A-001', customer='Elif Şahin', staff='ayse', service='boya', date='2027-01-11', time='10:00'),
    dict(id='A-002', customer='Can Öztürk', staff='mert', service='kesim', date='2027-01-11', time='10:00'),
    dict(id='A-003', customer='Selin Yıldız', staff='ayse', service='kesim', date='2027-01-11', time='14:30'),
]


class Store:
    """Tek kilit altında oku-denetle-yaz. Başarısız işlem dosyayı değiştirmez."""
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

    def create(self, payload):
        with self.lock:
            data = self._read()
            new_id = f"A-{data['next']:03d}"
            appointments, appt = schedule.create(data['appointments'], payload, new_id)
            assert schedule.consistent(appointments)
            self._write(dict(next=data['next'] + 1, appointments=appointments))
            return appt

    def reschedule(self, appt_id, payload):
        with self.lock:
            data = self._read()
            appointments, appt = schedule.reschedule(data['appointments'], appt_id, payload)
            assert schedule.consistent(appointments)
            self._write(dict(data, appointments=appointments))
            return appt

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
            if self.path == '/api/state':
                return self.send(200, dict(
                    staff=schedule.STAFF, services={k: dict(name=n, minutes=m) for k, (n, m) in schedule.SERVICES.items()},
                    hours=dict(open=schedule.OPEN, close=schedule.CLOSE, step=schedule.STEP),
                    appointments=store.snapshot()))
            self.send(404, dict(code='not_found', message='Bulunamadı.'))

        def do_POST(self):
            try:
                if self.path == '/api/appointments':
                    return self.send(201, dict(appointment=store.create(self.body())))
                parts = self.path.split('/')
                if len(parts) == 5 and parts[:3] == ['', 'api', 'appointments'] and parts[4] == 'reschedule':
                    return self.send(200, dict(appointment=store.reschedule(parts[3], self.body())))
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
