import json, collections, os
RAW = '.'
SKIP = {'national.json', 'gov_long.json', 'international.json', 'indicator_list.json',
        'indicator_sizes.json', 'snapshot.json', 'gov_master.json'}
cnt = collections.Counter()
for fn in os.listdir(RAW):
    if not fn.endswith('.json') or fn in SKIP:
        continue
    d = json.load(open(f'{RAW}/{fn}'))
    if not isinstance(d, list):
        continue
    for r in d:
        if isinstance(r, dict) and r.get('INDICATOR') and r.get('VALUE') is not None:
            y = r.get('YEAR') or r.get('YEAR1')
            if y:
                cnt[(r['INDICATOR'], r['GOV_NAME'], int(str(y)[:4]))] += 1
multi = collections.Counter()
for (i, g, y), c in cnt.items():
    if c > 1:
        multi[i] += 1
print('indicators with more than one value per governorate-year:')
for i, c in multi.most_common():
    print(' ', c, i)
