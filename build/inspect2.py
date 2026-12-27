import json, collections
S = json.load(open('.'))
NAT = {n['id']: n for n in S['national']}
for iid in (879, 864, 899, 1362, 1240, 1107, 1360, 900, 822):
    n = NAT[iid]
    for k, rows in n['series'].items():
        us = collections.Counter(r['u'] for r in rows)
        if rows:
            print(iid, n['en'][:30], k, len(rows), dict(us), rows[-1]['d'], rows[-1]['v'])
print('--- govpop sample')
gp = S['govpop']
k = list(gp)[0]
print(k, gp[k])
print('govs', len(gp), 'years', sorted({y for g in gp for y in gp[g]})[:12])
print('--- intl indicators with Egypt')
rows = S['intl']['rows']
egy = collections.Counter(r[0] for r in rows if r[2] == 'Egypt')
print(len(egy))
for i, c in list(egy.items())[:20]:
    print(' ', i, c)
