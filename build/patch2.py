import json, collections

# ---- 1. patch prepare_gov to drop ambiguous indicators dynamically
p = '.'
s = open(p, encoding='utf-8').read()
if 'AMBIGUOUS' not in s:
    s = s.replace(
"""rows_out = []
inds = collections.OrderedDict()""",
"""rows_out = []
inds = collections.OrderedDict()

# first pass: detect indicators with two different published values for the same governorate-year
_seen = collections.defaultdict(set)
for key, (ar, en) in FILES.items():
    _p = os.path.join(D, key + '.json')
    if not os.path.exists(_p):
        continue
    for r in json.load(open(_p)):
        _i = r.get('INDICATOR'); _g = r.get('GOV_NAME')
        _y = r.get('YEAR') or r.get('YEAR1'); _v = r.get('VALUE')
        if _i and _g and _v is not None and _y:
            try:
                _seen[(_i, _g, int(str(_y)[:4]))].add(_v)
            except Exception:
                pass
AMBIGUOUS = {k[0] for k, v in _seen.items() if len(v) > 1}
print('ambiguous indicators excluded:', len(AMBIGUOUS), flush=True)
for _a in sorted(AMBIGUOUS):
    print('   -', _a, flush=True)""")
    s = s.replace(
"""        if ind == 'عدد مراكز الشباب':
            continue  # two different values per governorate-year in the source""",
"""        if ind in AMBIGUOUS:
            continue  # two different published values for the same governorate-year""")
    open(p, 'w', encoding='utf-8').write(s)
    print('prepare_gov patched for ambiguous indicators')

# ---- 2. verify.py: exact series keys + intl percentile
v = '.'
s = open(v, encoding='utf-8').read()
s = s.replace("""    else:
        # series: find matching indicator by value proximity across its periodicities
        cands = [v for k, v in page['series'].items() if v is not None]
        hit = any(v is not None and abs(v - exp) <= max(abs(exp) * 0.001, 0.011) for v in cands)
        results.append((label, exp, None, 'OK' if hit else 'MISMATCH'))""",
"""    else:
        # series: exact indicator|periodicity key, set up in the page script order
        key = series_keys.get(label)
        got = page['series'].get(key) if key else None
        cmp(label, exp, got, 0.001)""")
s = s.replace("""checks = []  # (key, expected, tolerance)""",
"""checks = []  # (key, expected, tolerance)
series_keys = {}""")
s = s.replace("""    v, d = latest(iid, per)
    checks.append((label, v, 0.01))""",
"""    v, d = latest(iid, per)
    checks.append((label, v, 0.01))
    series_keys[label] = f"{iid}|{per}\"""")
s = s.replace("""if lp:
    checks.append(('intl_lpi_countries', max(r['NoOfCountries'] for r in lp), 0.01))""",
"""if lp:
    n_lp = max(r['NoOfCountries'] for r in lp)
    egy_lp = [r for r in lp if r.get('CountryName_E') == 'Egypt']
    if egy_lp:
        checks.append(('intl_egy_lpi_percentile', (n_lp - egy_lp[0]['Rank'] + 1) / n_lp * 100, 0.01))""")
s = s.replace("""    CMP_INTL='LogisticsPerformanceIndex'; render();
    out.intl.lpi_countries = num(txt(document.querySelectorAll('.kpi .v')[2]));""",
"""    CMP_INTL='LogisticsPerformanceIndex'; render();
    out.intl.lpi_percentile = num(txt(document.querySelectorAll('.kpi .v')[2]));""")
s = s.replace("""        elif label == 'intl_lpi_countries': cmp(label, exp, page['intl'].get('lpi_countries'), 0.001)""",
"""        elif label == 'intl_egy_lpi_percentile': cmp(label, exp, page['intl'].get('lpi_percentile'), 0.01)""")
open(v, 'w', encoding='utf-8').write(s)
print('verify.py patched')
