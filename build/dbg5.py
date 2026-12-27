import json, collections, os
RAW = '.'
for fn in ('literacy.json',):
    d = json.load(open(f'{RAW}/{fn}'))
    for ind in ('معدل الامية-ذكور', 'معدل الامية-اناث', 'معدل الامية-10 سنوات فأكثر'):
        rows = [r for r in d if r['INDICATOR'] == ind]
        ys = collections.Counter(r.get('YEAR') for r in rows)
        vals = [r['VALUE'] for r in rows]
        print(fn, ind, len(rows), dict(ys), 'min', min(vals) if vals else None, 'max', max(vals) if vals else None)
    # show a few 2018 male rows
    rows = [r for r in d if r['INDICATOR'] == 'معدل الامية-ذكور' and r.get('YEAR') == 2018]
    print('sample 2018 male:', [(r['GOV_NAME'], r['VALUE']) for r in rows[:5]])
