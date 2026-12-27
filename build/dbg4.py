import json, collections
d = json.load(open('.'))
c = collections.Counter((r['INDICATOR'], r.get('YEAR')) for r in d)
for k in sorted({k[0] for k in c}):
    ys = sorted(y for (i, y) in c if i == k and y)
    print(k, ys)
