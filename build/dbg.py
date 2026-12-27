import json, collections
d = json.load(open('.'))
c = collections.Counter((r['INDICATOR'], r.get('YEAR')) for r in d if r['INDICATOR'] == 'عدد مراكز الشباب')
print(sorted(c.items()))
lib = json.load(open('.'))
c2 = collections.Counter((r['INDICATOR'], r.get('YEAR')) for r in lib if r['INDICATOR'] == 'عدد المكتبات')
print(sorted(c2.items())[:12])
