import json, collections
d = json.load(open('.'))
rows = [r for r in d if r['INDICATOR'] == 'عدد مراكز الشباب' and r.get('YEAR') == 2018]
by = collections.defaultdict(list)
for r in rows:
    by[r['GOV_NAME']].append(r['VALUE'])
print('governorates', len(by))
diffs = {g: v for g, v in by.items() if len(set(v)) > 1}
print('governorates with differing duplicate values:', len(diffs))
for g, v in list(diffs.items())[:5]:
    print(' ', g, v)
print('sample equal:', list(by.items())[:2])
