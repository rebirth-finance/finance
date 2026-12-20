"""Create history-free review packets and timestamp evidence outside the checkout."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def pin(body):
    rows = [s.strip() for s in body.splitlines() if s.strip().startswith("Başlangıç commit'i:")]
    if len(rows) != 1 or not re.fullmatch(r"Başlangıç commit'i: [0-9a-f]{40}",rows[0]):
        raise SystemExit("Görev gövdesine tek bir tam başlangıç commit'i yaz.")
    return rows[0].split()[-1]


def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT)


def packet(body, dest):
    rev = pin(body)
    if git('rev-parse','--verify',rev+'^{commit}').decode().strip()!=rev:
        raise SystemExit('Görev sürümü bulunamadı')
    files=git('ls-tree','-rz',rev).split(b'\0')
    dest.mkdir(parents=True,exist_ok=False)
    for row in filter(None,files):
        meta, raw = row.split(b'\t',1)
        mode, kind, oid = meta.decode().split()
        path = Path(raw.decode())
        if mode not in ('100644','100755') or kind!='blob' or '..' in path.parts or path.is_absolute():
            raise SystemExit('Desteklenmeyen kayıt: '+str(path))
        if path.parts[0] not in {'tools','examples','apps','products','docs','disciplines','workspace','README.md','AGENTS.md'}:
            continue
        if path.parts[0]=='workspace' and path.name not in {'GUIDE.md','RECORDS.md','AUDIT.md','STATUS.md'}:
            continue
        if path.name=='PILOT.md' and path.parts[0]=='examples':
            # Retain product decisions without the log of previous agents' results.
            text=git('cat-file','blob',oid).decode()
            data=('# Decisions\n\n'+'\n'.join(s for s in text.splitlines() if re.match(r'^D[0-9]+ ',s))+'\n').encode()
        elif path.as_posix() in {'workspace/AUDIT.md','workspace/STATUS.md','examples/rebirth-finance/P05.md'}:
            data=b'# Independent review\n\nSee TASK.md.\n'
        else:
            data=git('cat-file','blob',oid)
        file=dest/path
        file.parent.mkdir(exist_ok=True,parents=True)
        file.write_bytes(data)
    (dest/'TASK.md').write_text(body,encoding='utf8')
    print('Hazır',rev,dest)


def record(data, action, note, now):
    events=data['events']
    kinds=[e['event'] for e in events]
    if not note.strip():
        raise SystemExit('Kanıt veya açıklama gerekli')
    if events and now<events[-1]['at']:
        raise SystemExit('Saat geriye gitti')
    waiting=bool(kinds and kinds[-1]=='wait')
    if (action=='resume') != waiting:
        raise SystemExit('Bekleme ve devam olayları eşleşmeli')
    if (action in {'first','accept','start'} and action in kinds or
        action=='accept' and 'first' not in kinds or
        action=='escaped' and 'accept' not in kinds or
        'accept' in kinds and action!='escaped'):
        raise SystemExit('Geçersiz olay sırası')
    events.append(dict(at=now,event=action,note=note))


def summary(data):
    events=data['events']
    kinds=[e['event'] for e in events]
    times=[datetime.fromisoformat(e['at']) for e in events]
    waited=sum((times[i]-times[i-1]).total_seconds() for i,k in enumerate(kinds) if k=='resume')
    elapsed=(times[kinds.index('first')]-times[0]).total_seconds() if 'first' in kinds else None
    first=kinds.index('first') if 'first' in kinds else len(kinds)
    return dict(model=data['model'],commit=data['commit'],first_seconds=elapsed,
                wait_seconds=waited,waiting=kinds[-1]=='wait',
                iterations_before_first=kinds[:first].count('fix'),
                corrections_after_first=kinds[first:].count('fix'),
                corrections=kinds.count('fix'),handoffs=kinds.count('relay'),
                guidance=kinds.count('guide'),escaped=kinds.count('escaped') if 'escaped' in kinds else None,
                accepted='accept' in kinds,events=events)


def main():
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='action',required=True)
    for action in ['packet','start','first','wait','resume','guide','relay','fix','accept','escaped','report']:
        p=sub.add_parser(action)
        p.add_argument('output',type=Path)
        if action in ('packet','start'):
            p.add_argument('body',type=Path)
        if action=='start':
            p.add_argument('model')
        elif action not in ('packet','report'):
            p.add_argument('note')
    args=parser.parse_args()
    path=args.output.resolve()
    if path.is_relative_to(ROOT):
        parser.error('Çıktı depo dışında olmalı')
    now=datetime.now(timezone.utc).isoformat(timespec='milliseconds')
    if args.action in ('packet','start'):
        body=args.body.read_text(encoding='utf8')
        if args.action=='packet':
            return packet(body,path)
        revision=pin(body)
        # A packet has no Git database. Its immutable input is TASK.md.
        if (ROOT/'.git').exists():
            if git('rev-parse','HEAD').decode().strip()!=revision or git('status','--porcelain'):
                raise SystemExit('Başlangıçta temiz ve doğru sürümü kullan.')
        elif not (ROOT/'TASK.md').exists() or (ROOT/'TASK.md').read_text(encoding='utf8')!=body:
            raise SystemExit('Görev paketi uyuşmuyor.')
        data=dict(model=args.model,commit=revision,events=[])
        record(data,'start',sha256(body.encode()).hexdigest(),now)
        with path.open('x',encoding='utf8') as stream:
            json.dump(data,stream,ensure_ascii=False,indent=2)
    else:
        data=json.loads(path.read_text(encoding='utf8'))
        if args.action!='report':
            record(data,args.action,args.note,now)
            path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(summary(data),ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
