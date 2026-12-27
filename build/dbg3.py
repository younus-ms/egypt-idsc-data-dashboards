import json
d = json.load(open('.'))
rows = [r for r in d if r['INDICATOR'] == 'عدد مراكز الشباب' and r.get('YEAR') == 2018]
for r in rows[:6]:
    print({k: r[k] for k in ('OBJECTID', 'GOV_NAME', 'GOV_CODE', 'VALUE', 'YEAR')})
print('---')
cairo = [r for r in rows if r['GOV_NAME'] == 'محافظة القاهرة']
print(len(cairo), [(r['OBJECTID'], r['GOV_CODE'], r['VALUE']) for r in cairo])
print('--- all indicators count of dup patterns')
import collections
c = collections.Counter()
for r in d:
    c[(r['INDICATOR'], r['GOV_NAME'], r.get('YEAR'))] += 1
print(collections.Counter(c.values()))
