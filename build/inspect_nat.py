import json
nat = json.load(open('.'))
for n in nat:
    parts = []
    for k, rows in n['series'].items():
        if not rows: continue
        parts.append(f"{k}:{len(rows)}[{rows[0]['d'][:4]}..{rows[-1]['d'][:4]}]")
    u = ''
    for k, rows in n['series'].items():
        if rows:
            u = rows[-1]['u']; break
    print(f"{n['id']} | {n['en'][:45]:45s} | {' '.join(parts)} | {u}")
