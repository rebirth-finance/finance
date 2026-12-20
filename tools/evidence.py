"""Evidence checks shared by all projects. No product names or browser dependency."""
import json
from hashlib import sha256
from pathlib import Path


def digest(path):
    p = Path(path)
    if not p.resolve().is_relative_to(Path.cwd()) or not p.is_file():
        raise ValueError(f'Kaynak bulunamadı: {p}')
    return sha256(p.read_bytes()).hexdigest()


def check_rules(folder, records):
    for kind in ('business-rules', 'invariants'):
        known = {Path(r['path']) for r in records if kind in r['disciplines']}
        for path in (folder / kind).rglob('*.md'):
            if path.name != 'README.md' and path not in known:
                raise ValueError(f'Katalogda yok: {path}')
    for r in records:
        if 'rule_id' not in r:
            continue
        for name in r.get('tests', []):
            p = Path(name)
            code = {'.py','.js','.ts','.tsx','.jsx','.mjs','.cjs','.rs','.go','.sh','.java',
                    '.cs','.php','.rb','.kt','.swift','.sql','.feature','.cpp','.c','.dart'}
            if p.suffix.lower() not in code or not p.read_bytes().strip():
                raise ValueError(f'Geçersiz test kaynağı: {name}')


def verify_media(folder, assets, stale, accept):
    """Bind reviewed bytes, metadata and inputs. Never accept as a side effect of build."""
    book = folder / 'reviews.json'
    reviews = json.loads(book.read_text(encoding='utf8')) if book.exists() else {}
    if not assets and not reviews and not accept:
        return []
    unknown = (set(reviews) | set(stale) | set(accept)) - assets.keys()
    if unknown:
        raise ValueError(f'Bilinmeyen görsel: {sorted(unknown)}')
    seen, active, proposed, problems = {}, set(), {}, []

    def visit(key):
        if key in seen:
            return seen[key]
        if key in active:
            raise ValueError(f'Döngüsel kaynak: {key}')
        active.add(key)
        r = assets[key]
        parents = {k: visit(k) for k in r['sources']}
        active.remove(key)
        inputs = {p: digest(p) for p in r.get('inputs', [])}
        meta = {k:v for k,v in r.items() if k not in ('status','areas','disciplines')}
        snapshot = [meta, digest(r['path']), inputs, parents]
        stamp = sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()
        seen[key] = stamp
        reasons = []
        if key in stale or r.get('status','current') != 'current':
            reasons.append('eski veya inceleme bekliyor')
        for k in parents:
            parent = assets[k]
            if parent.get('blocked'):
                reasons.append('kaynak ' + k)
            if parent['usage'] != 'public' and r['usage'] == 'public':
                reasons.append('izin ' + k)
        if key in accept:
            if reasons:
                raise ValueError(f'{key} onaylanamaz: {reasons}')
            proposed[key] = stamp
        elif reviews.get(key) != stamp:
            reasons.append('inceleme kaydı eksik veya değişti')
        if reasons:
            r['blocked'] = True
            problems.append(f"{folder.name}/{key} · " + ', '.join(reasons))
        return stamp

    for key in assets:
        visit(key)
    if proposed:
        book.write_text(json.dumps(dict(reviews, **proposed), indent=2, sort_keys=True)+'\n')
    return problems
