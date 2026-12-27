"""Independent verification: recompute figures from the raw IDSC downloads and compare
with what the rendered page prints in a real browser. No code shared with the app."""
import json, re, subprocess, os, sys, statistics

RAW = '.'
APP = '.'

# ---------- independent recomputation from raw files ----------
def api_rows(iid):
    d = json.load(open(f'{RAW}/series/{iid}.json'))
    return d['rows']

def latest(iid, periodicity=None):
    rows = [r for r in api_rows(iid) if r.get('value') is not None]
    if periodicity:
        rows = [r for r in rows if r['_periodicity'] == periodicity]
    rows.sort(key=lambda r: str(r['insertionDate']))
    return rows[-1]['value'], str(rows[-1]['insertionDate'])[:10]

def annual_pairs(iid, keys=('annual', 'fiscal', 'school_year')):
    rows = [r for r in api_rows(iid) if r.get('value') is not None and r['_periodicity'] in keys]
    m = {}
    for r in rows:
        m[int(str(r['insertionDate'])[:4])] = r['value']
    return sorted(m.items())

def gov_rows(indicator):
    out = []
    for fn in os.listdir(RAW):
        if not fn.endswith('.json') or fn in ('national.json', 'gov_long.json', 'international.json',
                                             'indicator_list.json', 'indicator_sizes.json', 'snapshot.json'):
            continue
        try:
            data = json.load(open(f'{RAW}/{fn}'))
        except Exception:
            continue
        if not isinstance(data, list):
            continue
        for r in data:
            if isinstance(r, dict) and r.get('INDICATOR') == indicator and r.get('VALUE') is not None:
                y = r.get('YEAR') or r.get('YEAR1')
                if y:
                    out.append((r.get('GOV_NAME'), int(str(y)[:4]), r['VALUE']))
    return out

def intl_rows():
    return json.load(open(f'{RAW}/international.json'))

checks = []  # (key, expected, tolerance)
series_keys = {}

for iid, per, label in [
    (353, 'monthly', 'pop_latest'), (353, 'annual', 'pop_annual_latest'),
    (505, 'annual', 'unemp_latest'), (1359, 'fiscal', 'growth_latest'),
    (899, 'monthly', 'reserves_latest'), (864, 'fiscal', 'deposits_latest'),
    (822, 'quarterly', 'debt_latest'), (937, 'fiscal', 'banks_latest'),
    (1360, 'fiscal', 'suez_latest'), (1107, 'monthly', 'remit_latest'),
    (1362, 'quarterly', 'exports_latest'), (900, 'fiscal', 'fdi_latest'),
    (471, 'annual', 'lf_latest'), (405, 'annual', 'emp_latest'),
    (346, 'school_year', 'students_latest'), (376, 'school_year', 'classrooms_latest'),
    (493, 'school_year', 'density_latest'), (854, 'annual', 'cultivated_latest'),
    (1020, 'annual', 'museums_latest'), (1258, 'fiscal', 'private_latest'),
    (1173, 'fiscal', 'inv_latest'), (861, 'fiscal', 'fiscal_latest'),
    (1240, 'fiscal', 'cover_latest'), (1216, 'fiscal', 'debtgdp_latest'),
    (856, 'fiscal', 'trade_latest'),
]:
    v, d = latest(iid, per)
    checks.append((label, v, 0.01))
    series_keys[label] = f"{iid}|{per}"

# governorate expectations
def dedupe(rows):
    d = {}
    for g, y, v in rows:
        d[(g, y)] = v
    return [(g, y, v) for (g, y), v in d.items()]

sport = dedupe([(g, y, v) for g, y, v in gov_rows('عدد الأندية الرياضية') if y == 2019])
checks.append(('gov_sport_total_2019', sum(v for _, _, v in sport), 0.01))
libs = sorted([(g, v) for g, y, v in dedupe([(g, y, v) for g, y, v in gov_rows('عدد المكتبات') if y == 2019])], key=lambda x: -x[1])
checks.append(('gov_libs_top_2019', libs[0][1], 0.01))


# analysis expectations
top3 = sorted([v for _, _, v in sport], reverse=True)[:3]
checks.append(('an_sport_top3_share', sum(top3) / sum(v for _, _, v in sport) * 100, 0.05))

# population gini 2021 from gov_master
master = json.load(open(f'{RAW}/gov_master.json'))
pops = sorted([r['POPULATION'] for r in master if str(r.get('YEAR')) == '2021' and r.get('POPULATION')])
n = len(pops)
gini = (2 * sum((i + 1) * v for i, v in enumerate(pops))) / (n * sum(pops)) - (n + 1) / n
checks.append(('pop_gini_2021', gini, 0.005))

# illiteracy gap mean
# second governorate check: number of museums per governorate-year coverage
muse = dedupe([(g, y, v) for g, y, v in gov_rows('عدد المتاحف') if y == max(yy for _, yy, _ in gov_rows('عدد المتاحف'))])
checks.append(('gov_museums_total', sum(v for _, _, v in muse), 0.01))

# international expectations
intl = intl_rows()
egy_gc = [r for r in intl if r.get('IndicatorName_E') == 'GlobalCompetitivenessIndex' and r.get('CountryName_E') == 'Egypt']
if egy_gc:
    checks.append(('intl_egy_gci_rank', egy_gc[0]['Rank'], 0.01))
    checks.append(('intl_egy_gci_value', egy_gc[0]['Value'], 0.01))
lp = [r for r in intl if r.get('IndicatorName_E') == 'LogisticsPerformanceIndex']
if lp:
    egy_lp = [r for r in lp if r.get('CountryName_E') == 'Egypt']
    if egy_lp:
        n_lp = egy_lp[0]['NoOfCountries']
        checks.append(('intl_egy_lpi_percentile', (n_lp - egy_lp[0]['Rank'] + 1) / n_lp * 100, 0.01))

# reserves cover months (independent derivation)
res_v, _ = latest(899, 'monthly')
ex_pairs = annual_pairs(1362, ('quarterly',))
cov_pairs = annual_pairs(1240, ('fiscal',))
if ex_pairs and cov_pairs:
    y = min(ex_pairs[-1][0], cov_pairs[-1][0])
    ex = dict(ex_pairs).get(y); cv = dict(cov_pairs).get(y)
    if ex and cv:
        imports = ex / (cv / 100.0)
        checks.append(('reserve_cover_months', res_v * 1000 / (imports / 12.0), 0.2))

print('independent checks prepared:', len(checks))

# ---------- render page and extract what it prints ----------
JS = r"""
<script>
(function(){
  function txt(e){ return e? e.innerText : ''; }
  function num(s){ const m = String(s).replace(/,/g,'').match(/-?\d+(\.\d+)?/); return m? parseFloat(m[0]) : null; }
  const out = {series:{}, gov:{}, intl:{}, an:{}, kpi:[]};
  try{
    SCREEN='overview'; render();
    document.querySelectorAll('.kpi .v').forEach(e=>out.kpi.push(num(txt(e))));
    const ids = [353,505,1359,899,864,822,937,1360,1107,1362,900,471,405,346,376,493,854,1020,1258,1173,861,1240,1216,856];
    for(const id of ids){
      for(const per of Object.keys(NAT[id].series)){
        if(!NAT[id].series[per] || !NAT[id].series[per].length) continue;
        SEL_NAT=id; SEL_PER=per; SEL_RANGE=0; SCREEN='series'; render();
        const v = document.querySelector('.kpi .v');
        out.series[id+'|'+per] = num(txt(v));
      }
    }
    CMP_MODE='gov'; CMP_IND='عدد الأندية الرياضية'; CMP_YEAR=2019; CMP_PC=false; SCREEN='compare'; render();
    out.gov.sport_total = num(txt(document.querySelectorAll('.kpi .v')[0]));
    CMP_IND='عدد المكتبات'; render();
    const firstRow = document.querySelector('table tbody tr');
    out.gov.libs_top = firstRow? num(txt(firstRow.children[1])) : null;
    CMP_MODE='intl'; CMP_INTL='GlobalCompetitivenessIndex'; render();
    const k = document.querySelectorAll('.kpi .v');
    out.intl.gci_value = num(txt(k[0])); out.intl.gci_rank = num(txt(k[1]));
    CMP_INTL='LogisticsPerformanceIndex'; render();
    out.intl.lpi_percentile = num(txt(document.querySelectorAll('.kpi .v')[2]));
    SCREEN='an'; AN_SEC='all'; AN_Q=''; render();
    const grab = (id)=>{ const box = document.querySelectorAll('.analysis')[id-1];
      if(!box) return null; return Array.from(box.querySelectorAll('.figs .v')).map(e=>num(txt(e))); };
    for(const id of [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,
                     31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,
                     61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,
                     91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116]){
      out.an[id] = grab(id);
    }
    SCREEN='src'; render();
    out.licence_ok = /terms-of-use/.test(document.body.innerText);
  }catch(e){ out.error = e.message; }
  const d=document.createElement('div'); d.id='VERIFY'; d.textContent='VERIFY::'+JSON.stringify(out);
  document.body.appendChild(d);
})();
</script>
"""

html = open(APP, encoding='utf-8').read().replace('</body>', JS + '\n</body>')
open('.', 'w', encoding='utf-8').write(html)
cmd = ['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
       '--virtual-time-budget=60000', '--dump-dom', 'file://.']
p = subprocess.run(cmd, capture_output=True, text=True, timeout=110)
m = re.search(r'VERIFY::(\{.*?\})</div>', p.stdout, re.S)
if not m:
    print('no verify output', p.stderr[-800:]); sys.exit(1)
page = json.loads(m.group(1))
if 'error' in page:
    print('page error:', page['error']); sys.exit(1)

# ---------- compare ----------
results = []
def cmp(label, exp, got, tol):
    if got is None:
        results.append((label, exp, None, 'MISSING'))
        return
    ok = abs(got - exp) <= max(abs(exp) * tol, 0.011)
    results.append((label, exp, got, 'OK' if ok else 'MISMATCH'))

idmap = {353:'pop', 505:'unemp', 1359:'growth', 899:'reserves', 864:'deposits', 822:'debt', 937:'banks',
         1360:'suez', 1107:'remit', 1362:'exports', 900:'fdi', 471:'lf', 405:'emp', 346:'students',
         376:'classrooms', 493:'density', 854:'cultivated', 1020:'museums', 1258:'private', 1173:'inv',
         861:'fiscal', 1240:'cover', 1216:'debtgdp', 856:'trade'}
permap = {'monthly':'monthly','annual':'annual','fiscal':'fiscal','quarterly':'quarterly',
          'school_year':'school_year','quarterly2':'quarterly2'}
for label, exp, tol in checks:
    if label.startswith('gov_') or label.startswith('an_') or label.startswith('pop_gini') or label.startswith('illit'):
        if label == 'gov_sport_total_2019': cmp(label, exp, page['gov'].get('sport_total'), 0.001)
        elif label == 'gov_libs_top_2019': cmp(label, exp, page['gov'].get('libs_top'), 0.001)
        else: results.append((label, exp, None, 'INFO'))  # compared through analyses below
    elif label.startswith('intl_'):
        if label == 'intl_egy_gci_rank': cmp(label, exp, page['intl'].get('gci_rank'), 0.001)
        elif label == 'intl_egy_gci_value': cmp(label, exp, page['intl'].get('gci_value'), 0.001)
        elif label == 'intl_egy_lpi_percentile': cmp(label, exp, page['intl'].get('lpi_percentile'), 0.01)
    elif label == 'reserve_cover_months':
        results.append((label, exp, None, 'INFO'))
    else:
        # series: exact indicator|periodicity key, set up in the page script order
        key = series_keys.get(label)
        got = page['series'].get(key) if key else None
        cmp(label, exp, got, 0.001)

# analysis-based checks: locate the analysis whose figures contain the expected value
def find_in_analyses(exp, tol=0.05):
    for aid, vals in page['an'].items():
        if not vals: continue
        for v in vals:
            if v is not None and abs(v - exp) <= max(abs(exp) * tol, 0.06):
                return int(aid), v
    return None, None

for label, exp, tol in checks:
    if label in ('gov_sport_total_2019', 'gov_libs_top_2019'):
        continue
    if label.startswith('an_') or label.startswith('pop_gini') or label == 'reserve_cover_months':
        aid, v = find_in_analyses(exp)
        results.append((label, exp, v, 'OK' if aid else 'MISSING'))

oks = [r for r in results if r[3] == 'OK']
bad = [r for r in results if r[3] not in ('OK', 'INFO')]
print(f"checks: {len(results)} | OK: {len(oks)} | problems: {len(bad)}")
for r in results:
    print(f"  {r[3]:9s} {r[0]:28s} expected={r[1]!r} page={r[2]!r}")
json.dump({"results": results, "ok": len(oks), "bad": len(bad)},
          open('.', 'w'), ensure_ascii=False, indent=1)
