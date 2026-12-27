import json, collections
gov = json.load(open('.'))
cnt = collections.Counter()
vals = collections.defaultdict(set)
for r in gov:
    k = (r['i'], r['g'], r['y'])
    cnt[k] += 1
    vals[k].add(r['v'])
amb = collections.Counter()
for (i, g, y), c in cnt.items():
    if c > 1 and len(vals[(i, g, y)]) > 1:
        amb[i] += 1
print('ambiguous indicators inside gov_long (differing values for same gov-year):')
for i, c in amb.most_common():
    print(' ', c, i)
print('total indicators', len({r['i'] for r in gov}))
