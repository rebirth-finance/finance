"""Follow declared relationships. Text matches are hints, not verified edges."""
from pathlib import Path
import re


def inherited_areas(assets):
    cache = {}

    def areas(key):
        if key not in cache:
            item = assets[key]
            values = list(item['areas'])
            for parent in item['sources']:
                values.extend(areas(parent))
            cache[key] = list(dict.fromkeys(values))
        return cache[key]

    # verify_media has already rejected cycles and unknown source IDs.
    for key, item in assets.items():
        item['areas'] = areas(key)


def impact(pid, data, key):
    assets = data['ids']
    records = data['records']
    rules = {r['rule_id']: r for r in records if 'rule_id' in r}
    paths = {r['path'] for r in records}
    if key not in assets and key not in rules and key not in paths:
        raise SystemExit('Bilinmeyen kimlik veya kayıt yolu: ' + key)
    start = rules[key]['path'] if key in rules else key
    seen = {start}
    edges = []
    pending = [start]
    # Path and ID nodes allow a consumer to feed another asset.
    graph = {}
    for r in records:
        node = r.get('asset', r['path'])
        for parent in r.get('sources', []) + r.get('uses', []) + ([start] if start in r.get('inputs', []) else []):
            graph.setdefault(parent, []).append(node)
        if 'asset' in r:
            graph.setdefault(r['path'], []).append(node)
    while pending:
        src = pending.pop(0)
        for dst in graph.get(src, []):
            edges.append([src,dst])
            if dst not in seen:
                seen.add(dst)
                pending.append(dst)
    inputs = {p for k in seen if k in assets for p in assets[k].get('inputs', [])}
    scope = {a for r in records if r.get('asset',r['path']) in seen for a in r['areas']}
    related = [r for r in rules.values() if r['path'] in inputs | seen or scope.intersection(r['areas'])]
    tests = {t for r in related for t in r.get('tests', [])}
    terms = {key} | (seen & assets.keys())
    for k in seen & assets.keys():
        meta = assets[k].get('metadata',{})
        if meta.get('state'):
            terms.add(meta['state'])
        terms.add(assets[k]['title'].split(' · ')[-1].strip('◷✓×? '))
    pattern = re.compile('|'.join(re.escape(s) for s in sorted(terms) if s))
    hits = {}
    candidates = paths | tests | inputs | {str(p) for p in Path('tools').glob('test*.py')}
    for name in sorted(candidates):
        p = Path(name)
        if p.suffix not in {'.html','.py','.js','.ts','.md','.tsx','.jsx','.css'} or not p.is_file():
            continue
        lines = [i for i,line in enumerate(p.read_text(encoding='utf8').splitlines(),1) if pattern.search(line)]
        if lines:
            hits[name] = lines
    return dict(product=pid, query=key, areas=sorted(scope),
                capability_sources=[r['path'] for r in records if '/capabilities/' in r['path'] and scope.intersection(r['areas'])],
                edges=edges,
                assets={k:dict(path=r['path'],sources=r['sources'],usage=r['usage'],
                               review='blocked' if r.get('blocked') else 'reviewed')
                        for k,r in assets.items() if k in seen},
                consumers=sorted(seen & paths - {start}), inputs=sorted(inputs),
                related_rules={r['rule_id']:r['path'] for r in related},
                tests=sorted(tests), search_hints=hits)
