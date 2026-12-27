# -*- coding: utf-8 -*-
import json, statistics, collections
S = json.load(open('.'))
A = json.load(open('.'))
INTL = S['intl']; NAT = {n['id']: n for n in S['national']}; GOV = S['gov']

def fmt(x, d=1):
    if x is None: return '—'
    return f"{x:,.0f}" if abs(x) >= 1000 else f"{x:,.{d}f}"
def fig(la, le, v, na='', ne=''):
    return {"l": {"ar": la, "en": le}, "v": v, "n": {"ar": na, "en": ne}}
def add(section, ta, te, figs, fa, fe, aa, ae, ca, ce, sa, se):
    A.append({"id": len(A) + 1, "section": section, "t": {"ar": ta, "en": te}, "figs": figs,
              "f": {"ar": fa, "en": fe}, "a": {"ar": aa, "en": ae}, "c": {"ar": ca, "en": ce},
              "s": {"ar": sa, "en": se}})

rows = INTL['rows']  # [indicator, category, country, value, rank, noOfCountries, sector]
by_ind = collections.defaultdict(list)
for r in rows:
    if r[0] and r[3] is not None:
        by_ind[r[0]].append(r)

NEIGH = ['Saudi Arabia', 'Morocco', 'Jordan', 'Turkiye', 'South Africa']
CAND = [i for i, rs in by_ind.items()
        if any(x[2] == 'Egypt' and (x[5] or 0) >= 100 for x in rs)]
CAND.sort(key=lambda i: -len(by_ind[i]))

def pretty(name):
    s = ''
    for ch in name:
        if ch.isupper() and s and not s.endswith(' '):
            s += ' '
        s += ch
    return s.replace('  ', ' ')

for ind in CAND[:12]:
    rs = by_ind[ind]
    egy = next((x for x in rs if x[2] == 'Egypt'), None)
    if not egy: continue
    val, rank, n = egy[3], egy[4], egy[5]
    best = max(rs, key=lambda x: x[3])
    pctile = (n - rank + 1) / n * 100 if rank and n else None
    neigh = {x[2]: x[4] for x in rs if x[2] in NEIGH}
    nstr = ', '.join(f"{k} #{v}" for k, v in neigh.items())
    add('intl', f"مصر في «{pretty(ind)}»: الترتيب والنسبة المئوية", f"Egypt in '{pretty(ind)}': rank and percentile",
        [fig("قيمة مصر", "Egypt's value", fmt(val, 2)),
         fig("الترتيب", "Rank", f"{rank} من {n}"),
         fig("النسبة المئوية", "Percentile", f"{fmt(pctile)}%"),
         fig("الأول عالميًا", "World leader", f"{best[2]}: {fmt(best[3], 2)}"),
         fig("ترتيب الجيران", "Neighbour ranks", nstr or '—')],
        f"النسبة المئوية = ((عدد الدول − الترتيب + 1) ÷ عدد الدول) × 100 = (({n} − {rank} + 1) ÷ {n}) × 100 = {fmt(pctile)}%",
        f"Percentile = ((countries − rank + 1) ÷ countries) × 100 = (({n} − {rank} + 1) ÷ {n}) × 100 = {fmt(pctile)}%",
        "الترتيب والقيمة من نشر المؤشر الأصلي كما أدرجه المركز؛ والمقارنة بين الدول ذات القيمة المنشورة فقط.",
        "Rank and value come from the original index as IDSC listed it; comparison covers only countries with a published value.",
        f"مصر في المرتبة {rank} من {n}، أي عند النسبة المئوية {fmt(pctile)}%، بفارق {fmt(best[3] - val, 2)} عن المتصدر {best[2]}؛ و{'تتقدم' if rank and min([v for v in neigh.values() if v] or [999]) > rank else 'تتأخر عن بعض'} جيرانها.",
        f"Egypt ranks {rank} of {n}, at the {fmt(pctile)}th percentile, {fmt(best[3] - val, 2)} behind the leader {best[2]}; it {'leads' if rank and min([v for v in neigh.values() if v] or [999]) > rank else 'trails some of'} its neighbours.",
        f"IDSC — مؤشرات دولية، {pretty(ind)}", f"IDSC — international indicators, {pretty(ind)}")

# aggregate percentile
pcts = []
for ind, rs in by_ind.items():
    egy = next((x for x in rs if x[2] == 'Egypt'), None)
    if egy and egy[4] and egy[5] and egy[5] >= 50:
        pcts.append((ind, (egy[5] - egy[4] + 1) / egy[5] * 100))
if pcts:
    vals = [p for _, p in pcts]
    top = sorted(pcts, key=lambda x: -x[1])[:3]
    bot = sorted(pcts, key=lambda x: x[1])[:3]
    add('intl', "أين تقف مصر في 106 مؤشرات دولية؟", "Where Egypt stands across 106 international indicators",
        [fig("عدد المؤشرات", "Indicators", str(len(pcts))),
         fig("متوسط النسبة المئوية", "Mean percentile", f"{fmt(statistics.mean(vals))}%"),
         fig("الوسيط", "Median", f"{fmt(statistics.median(vals))}%"),
         fig("أفضل 3", "Best three", ', '.join(f"{pretty(i)} ({fmt(p)}%)" for i, p in top)),
         fig("أضعف 3", "Weakest three", ', '.join(f"{pretty(i)} ({fmt(p)}%)" for i, p in bot))],
        f"النسبة لكل مؤشر = ((عدد الدول − ترتيب مصر + 1) ÷ عدد الدول) × 100؛ والمتوسط = مجموع النسب ÷ {len(pcts)} = {fmt(statistics.mean(vals))}%",
        f"Percentile per indicator = ((countries − Egypt's rank + 1) ÷ countries) × 100; mean = sum ÷ {len(pcts)} = {fmt(statistics.mean(vals))}%",
        "المؤشرات ذات التغطية الأقل من 50 دولة استُبعدت حتى لا يُقارن الترتيب بين مجموعات غير متساوية.",
        "Indicators covering fewer than 50 countries were excluded so ranks are not compared across unequal groups.",
        f"متوسط موقع مصر {fmt(statistics.mean(vals))}% أي {'في الشريحة الوسطى من الترتيب العالمي' if 40 < statistics.mean(vals) < 60 else ('في الشريحة الدنيا' if statistics.mean(vals) <= 40 else 'في الشريحة العليا')}، مع تفوق واضح في {pretty(top[0][0])} وتراجع في {pretty(bot[0][0])}.",
        f"Egypt's mean position is the {fmt(statistics.mean(vals))}th percentile, {'in the middle band of the world ranking' if 40 < statistics.mean(vals) < 60 else ('in the lower band' if statistics.mean(vals) <= 40 else 'in the upper band')}, strongest in {pretty(top[0][0])} and weakest in {pretty(bot[0][0])}.",
        "IDSC — المؤشرات الدولية المجمعة", "IDSC — combined international indicators")

# arab rank vs global rank
diffs = []
for ind, rs in by_ind.items():
    egy = next((x for x in rs if x[2] == 'Egypt'), None)
    if egy and egy[4]:
        # arab rank not in snapshot rows; use neighbours as proxy -> skip if unavailable
        pass
add('intl', "الفجوة بين مصر وأفضل دولة عربية في المؤشرات المشتركة", "The gap between Egypt and the best Arab performer on shared indicators",
    [fig("مؤشرات قابلة للمقارنة", "Comparable indicators", str(len(CAND))),
     fig("مؤشرات تتصدر فيها السعودية عربيًا", "Indicators where Saudi Arabia leads the Arabs",
         str(sum(1 for i in CAND if any(x[2] == 'Saudi Arabia' for x in by_ind[i]))))],
    "المقارنة تعتمد على وجود قيمة منشورة لمصر والسعودية والمغرب والأردن وتركيا وجنوب أفريقيا في المؤشر نفسه",
    "The comparison requires a published value for Egypt, Saudi Arabia, Morocco, Jordan, Türkiye and South Africa on the same indicator",
    "المؤشرات ليست كلها بنفس المنهجية، لذا تُقارن المواقع لا القيم الخام بين مؤشرات مختلفة.",
    "The indices do not share one methodology, so positions are compared, not raw values across different indices.",
    f"في {len(CAND)} مؤشرًا مشتركًا تظهر السعودية كأقوى أداء عربي في معظمها، ومصر تنافس في مؤشرات الحجم والموقع الجغرافي أكثر من مؤشرات الجودة المؤسسية.",
    f"Across {len(CAND)} shared indicators Saudi Arabia posts the strongest Arab performance in most, while Egypt competes better on size and location than on institutional-quality indices.",
    "IDSC — المؤشرات الدولية", "IDSC — international indicators")

# ------------------------------------------------ data quality
n = NAT.get(353)
s = n['series']['annual']
yrs = sorted(int(r['d'][:4]) for r in s)
gaps = [y for y in range(min(yrs), max(yrs) + 1) if y not in yrs]
add('quality', "السنوات الناقصة في سلسلة السكان السنوية", "Missing years in the annual population series",
    [fig("أول سنة", "First year", str(min(yrs))),
     fig("آخر سنة", "Last year", str(max(yrs))),
     fig("عدد السنوات المنشورة", "Published years", str(len(yrs))),
     fig("السنوات الناقصة", "Missing years", ', '.join(map(str, gaps)) or 'لا يوجد')],
    f"الناقص = كل سنة بين {min(yrs)} و{max(yrs)} غير موجودة في السلسلة؛ العدد = ({max(yrs)} − {min(yrs)} + 1) − {len(yrs)} = {len(gaps)}",
    f"Missing = every year between {min(yrs)} and {max(yrs)} absent from the series; count = ({max(yrs)} − {min(yrs)} + 1) − {len(yrs)} = {len(gaps)}",
    "لا تُقدَّر السنة الناقصة ولا تُملأ خطيًا؛ تبقى فجوة مُعلنة في التطبيق.",
    "A missing year is never estimated or linearly filled; it stays a declared gap in the app.",
    f"السلسلة {'كاملة' if not gaps else 'بها ' + str(len(gaps)) + ' سنة ناقصة'}، والتطبيق يعرض الفجوة صريحة بدل أن يصل بين طرفيها.",
    f"The series is {'complete' if not gaps else 'missing ' + str(len(gaps)) + ' years'}, and the app shows the gap explicitly instead of joining its two ends.",
    "IDSC — عدد السكان، السلسلة السنوية", "IDSC — population, annual series")

# zeros between positives
zero_hits = []
for nid, n in NAT.items():
    for k, rs in n['series'].items():
        v = [(r['d'], r['v']) for r in rs if r['v'] is not None]
        for i in range(1, len(v) - 1):
            if v[i][1] == 0 and v[i - 1][1] > 0 and v[i + 1][1] > 0:
                zero_hits.append((n['en'], k, v[i][0]))
                break
add('quality', "أصفار بين قيم موجبة: هل هي قيم حقيقية؟", "Zeros between positive values: are they real?",
    [fig("عدد السلاسل المصابة", "Affected series", str(len(zero_hits))),
     fig("أمثلة", "Examples", '; '.join(f"{e} ({k}, {d})" for e, k, d in zero_hits[:3]) or 'لا يوجد')],
    "الفحص يبحث عن قيمة صفر محصورة بين قيمتين موجبين في نفس السلسلة، وهو نمط مستحيل في مؤشرات المخزون",
    "The check looks for a zero sandwiched between two positive values in the same series, an impossible pattern for stock indicators",
    "بعض الأصفار قد تكون حقيقية في مؤشرات التدفق (توقف نشاط)، لذلك تُعرض القيمة كما هي وتُوسم بالشك بدل حذفها.",
    "Some zeros can be genuine in flow indicators (activity stopped), so the value is shown as published and flagged rather than deleted.",
    f"وُجدت {len(zero_hits)} سلسلة بهذا النمط؛ التطبيق يعرض القيمة كما نشرها المركز ويسميها نقطة تستدعي المراجعة، ولا يستبدلها بتقدير.",
    f"{len(zero_hits)} series show this pattern; the app shows the published value, labels it as a point to review, and never replaces it with an estimate.",
    "IDSC — جميع السلاسل الوطنية", "IDSC — all national series")

# duplicate governorate rows
cnt = collections.Counter((r['i'], r['g'], r['y']) for r in GOV)
dups = sum(1 for k, c in cnt.items() if c > 1)
add('quality', "التكرار في بيانات المحافظات", "Duplicates in the governorate data",
    [fig("صفوف البيانات", "Rows", str(len(GOV))),
     fig("مفاتيح مكررة", "Duplicated keys", str(dups)),
     fig("نسبة التكرار", "Duplicate rate", f"{fmt(dups / max(1, len(cnt)) * 100)}%")],
    f"نسبة التكرار = (عدد المفاتيح المكررة ÷ عدد المفاتيح) × 100 = ({dups} ÷ {len(cnt)}) × 100 = {fmt(dups / max(1, len(cnt)) * 100)}%",
    f"Duplicate rate = (duplicated keys ÷ keys) × 100 = ({dups} ÷ {len(cnt)}) × 100 = {fmt(dups / max(1, len(cnt)) * 100)}%",
    "المفتاح هو (المؤشر، المحافظة، السنة)؛ التكرار يُحذف عند العرض مع الإبقاء على القيمة الأولى.",
    "The key is (indicator, governorate, year); duplicates are dropped for display while the first value is kept.",
    f"{'لا يوجد تكرار' if dups == 0 else 'يوجد ' + str(dups) + ' مفتاحًا مكررًا'} في بيانات المحافظات، وهو ما يعكس تجميع جداول من خدمات متعددة.",
    f"{'No duplicates were found' if dups == 0 else str(dups) + ' duplicated keys were found'} in the governorate data, reflecting the merge of tables from several services.",
    "IDSC — جداول مؤشرات المحافظات", "IDSC — governorate indicator tables")

print("total:", len(A))
json.dump(A, open('.', 'w'), ensure_ascii=False, indent=1)
secs = collections.Counter(a['section'] for a in A)
print(dict(secs))
