p = '.'
s = open(p, encoding='utf-8').read()
if 'RATE_TOO_HIGH' not in s:
    s = s.replace(
"""print("rows", len(rows_out))""",
"""# drop 'rate' indicators whose published values exceed 100: a percentage cannot, so the column mixes units
_by_ind = collections.defaultdict(list)
for r in rows_out:
    _by_ind[r['i']].append(r['v'])
RATE_TOO_HIGH = {i for i, vs in _by_ind.items() if i.startswith('معدل') and max(vs) > 100}
if RATE_TOO_HIGH:
    print('rate indicators with values above 100 (excluded):', sorted(RATE_TOO_HIGH), flush=True)
    rows_out = [r for r in rows_out if r['i'] not in RATE_TOO_HIGH]

print("rows", len(rows_out))""")
    open(p, 'w', encoding='utf-8').write(s)
    print('patched rate rule')
