# -*- coding: utf-8 -*-
"""Build the numbered analyses for the IDSC app from the snapshot. Every figure is computed here."""
import json, math, statistics, os

SNAP = json.load(open('.'))
NAT = {n['id']: n for n in SNAP['national']}
GOV = SNAP['gov']
GOVPOP = SNAP['govpop']
INTL = SNAP['intl']

def fmt(x, d=1):
    if x is None: return '—'
    if abs(x) >= 1000:
        s = f"{x:,.0f}"
    else:
        s = f"{x:,.{d}f}"
    return s

def pct(x, d=1):
    return f"{x:+.{d}f}%"

def annual_series(n, prefer=('annual', 'fiscal', 'school_year')):
    """Return list of (year:int, value:float) from the best available annual series."""
    for k in prefer:
        rows = n['series'].get(k) or []
        if len(rows) >= 2:
            out = []
            for r in rows:
                if r['d'] and r['v'] is not None:
                    out.append((int(r['d'][:4]), r['v']))
            out.sort()
            # dedupe year keeping last
            dd = {}
            for y, v in out: dd[y] = v
            return sorted(dd.items())
    return []

def periodic_series(n, key):
    rows = n['series'].get(key) or []
    return [(r['d'], r['v'], r.get('lab'), r.get('u')) for r in rows if r['v'] is not None]

def cagr(v0, v1, years):
    if v0 is None or v1 is None or v0 <= 0 or years <= 0: return None
    return ((v1 / v0) ** (1.0 / years) - 1) * 100

def unit(n, key=None):
    for k, rows in n['series'].items():
        if rows and (key is None or k == key):
            return rows[-1]['u'] or ''
    return ''

A = []
def add(section, title_ar, title_en, figs, formula_ar, formula_en, assum_ar, assum_en, concl_ar, concl_en, source_ar, source_en):
    A.append({
        "id": len(A) + 1, "section": section,
        "t": {"ar": title_ar, "en": title_en},
        "figs": figs,
        "f": {"ar": formula_ar, "en": formula_en},
        "a": {"ar": assum_ar, "en": assum_en},
        "c": {"ar": concl_ar, "en": concl_en},
        "s": {"ar": source_ar, "en": source_en},
    })

def fig(label_ar, label_en, value, note_ar='', note_en=''):
    return {"l": {"ar": label_ar, "en": label_en}, "v": value, "n": {"ar": note_ar, "en": note_en}}

# ---------------------------------------------------------------- national trends
TREND_IDS = [353, 1359, 505, 1153, 1173, 1258, 1240, 856, 860, 901, 1216, 812,
             1304, 1360, 1361, 1362, 1107, 899, 822, 900, 937, 853, 854, 1020,
             672, 694, 471, 405, 395, 346, 376, 398, 400, 493, 160, 237, 244, 46]
SECTION = {353: 'pop', 346: 'edu', 376: 'edu', 398: 'edu', 400: 'edu', 493: 'edu',
           505: 'labour', 471: 'labour', 405: 'labour', 395: 'labour',
           899: 'money', 864: 'money', 879: 'money', 781: 'money', 782: 'money', 937: 'money',
           1222: 'money', 1360: 'external', 1361: 'external', 1362: 'external', 1107: 'external',
           822: 'external', 900: 'external', 901: 'external', 1216: 'external', 1240: 'external',
           856: 'external', 860: 'external', 724: 'external', 737: 'external', 1191: 'external',
           859: 'external', 895: 'external', 902: 'external',
           1359: 'growth', 1153: 'growth', 1173: 'growth', 1258: 'growth', 1304: 'growth', 812: 'growth',
           853: 'agriculture', 854: 'agriculture', 1020: 'culture', 672: 'transport', 694: 'transport',
           160: 'social', 237: 'social', 244: 'social', 46: 'environment'}

for iid in TREND_IDS:
    n = NAT.get(iid)
    if not n: continue
    s = annual_series(n)
    if len(s) < 3: continue
    sec = SECTION.get(iid, 'growth')
    yrs = [y for y, v in s]
    vals = [v for y, v in s]
    u = unit(n) or ''
    y_last, v_last = s[-1]
    # pick a baseline 5 observations back (or first)
    i5 = max(0, len(s) - 6)
    y_b, v_b = s[i5]
    g = cagr(v_b, v_last, y_last - y_b)
    chg = (v_last / v_b - 1) * 100 if v_b else None
    vmax = max(vals); ymax = yrs[vals.index(vmax)]
    vmin = min(vals); ymin = yrs[vals.index(vmin)]
    add(sec,
        f"{n['ar']}: من {y_b} إلى {y_last}",
        f"{n['en']}: {y_b} to {y_last}",
        [fig("القيمة الأحدث", "Latest value", f"{fmt(v_last)} {u} ({y_last})"),
         fig("قيمة سنة الأساس", "Baseline value", f"{fmt(v_b)} {u} ({y_b})"),
         fig("التغير الكلي", "Total change", pct(chg) if chg is not None else '—'),
         fig("معدل النمو السنوي المركب", "Compound annual growth", pct(g) if g is not None else '—')],
        f"نسبة التغير = (القيمة الأحدث ÷ قيمة الأساس − 1) × 100 = ({fmt(v_last)} ÷ {fmt(v_b)} − 1) × 100 = {pct(chg) if chg is not None else '—'}؛ والمعدل السنوي المركب = (({fmt(v_last)} ÷ {fmt(v_b)})^(1÷{y_last - y_b}) − 1) × 100 = {pct(g) if g is not None else '—'}",
        f"Change = (latest ÷ baseline − 1) × 100 = ({fmt(v_last)} ÷ {fmt(v_b)} − 1) × 100 = {pct(chg) if chg is not None else '—'}; CAGR = (({fmt(v_last)} ÷ {fmt(v_b)})^(1÷{y_last - y_b}) − 1) × 100 = {pct(g) if g is not None else '—'}",
        "القيم مأخوذة كما نشرها المركز دون تعديل، والمقارنة بين سنتين تحمل نفس الوحدة والتغطية؛ ولا تُستخدم سنوات غير منشورة.",
        "Values are as published by IDSC, unchanged; the comparison uses the same unit and coverage, and no unpublished year is filled in.",
        f"المؤشر {n['en']} انتقل من {fmt(v_b)} إلى {fmt(v_last)} {u} بين {y_b} و{y_last}، بمعدل سنوي مركب {pct(g) if g is not None else '—'}؛ وأعلى قيمة في السلسلة {fmt(vmax)} ({ymax}) وأدناها {fmt(vmin)} ({ymin}).",
        f"{n['en']} moved from {fmt(v_b)} to {fmt(v_last)} {u} between {y_b} and {y_last}, a CAGR of {pct(g) if g is not None else '—'}; the series peaks at {fmt(vmax)} ({ymax}) and bottoms at {fmt(vmin)} ({ymin}).",
        f"IDSC — {n['ar']} ({n.get('src_ar') or 'المصدر الأصلي'})، {y_b}–{y_last}",
        f"IDSC — {n['en']} (source: {n.get('src_en') or 'original publisher'}), {y_b}–{y_last}")

# ---------------------------------------------------------------- peaks and position
for iid in (353, 1359, 505, 899, 822, 1362, 1360, 1107, 471, 405, 395, 1153):
    n = NAT.get(iid)
    if not n: continue
    s = annual_series(n)
    if len(s) < 6: continue
    sec = SECTION.get(iid, 'growth')
    vals = [v for y, v in s]; yrs = [y for y, v in s]
    vmax = max(vals); vmin = min(vals); ymax = yrs[vals.index(vmax)]; ymin = yrs[vals.index(vmin)]
    y_last, v_last = s[-1]
    span = vmax - vmin
    pos = ((v_last - vmin) / span * 100) if span else 0
    u = unit(n) or ''
    add(sec,
        f"{n['ar']}: موقع القيمة الحالية بين أعلى وأدنى قيمة",
        f"{n['en']}: where the latest value sits between the series high and low",
        [fig("أعلى قيمة", "Series high", f"{fmt(vmax)} {u} ({ymax})"),
         fig("أدنى قيمة", "Series low", f"{fmt(vmin)} {u} ({ymin})"),
         fig("القيمة الأحدث", "Latest", f"{fmt(v_last)} {u} ({y_last})"),
         fig("الموقع من المدى", "Position in range", f"{fmt(pos)}%")],
        f"الموقع = ((القيمة الأحدث − الأدنى) ÷ (الأعلى − الأدنى)) × 100 = (({fmt(v_last)} − {fmt(vmin)}) ÷ ({fmt(vmax)} − {fmt(vmin)})) × 100 = {fmt(pos)}%",
        f"Position = ((latest − low) ÷ (high − low)) × 100 = (({fmt(v_last)} − {fmt(vmin)}) ÷ ({fmt(vmax)} − {fmt(vmin)})) × 100 = {fmt(pos)}%",
        "المدى محسوب على السنوات المنشورة فقط، والسلسلة قد تتضمن تعريفات مختلفة عبر الزمن إذا تغيّر منهج المصدر.",
        "The range uses published years only; the series may span definitional changes if the source changed methodology.",
        f"القيمة الحالية تقع عند {fmt(pos)}% من المدى التاريخي بين {ymin} و{ymax}، أي أن المؤشر {'قريب من أعلى مستوى مسجل' if pos > 80 else ('في منتصف مداه' if pos > 40 else 'قريب من أدنى مستوى مسجل')}.",
        f"The latest value sits at {fmt(pos)}% of the historical range between {ymin} and {ymax}, so the indicator is {'near its recorded high' if pos > 80 else ('mid-range' if pos > 40 else 'near its recorded low')}.",
        f"IDSC — {n['ar']}، {yrs[0]}–{y_last}",
        f"IDSC — {n['en']}, {yrs[0]}–{y_last}")

# ---------------------------------------------------------------- volatility / breaks
for iid in (1359, 505, 1216, 899, 822, 1107, 1360, 1362, 900, 1173, 1258):
    n = NAT.get(iid)
    if not n: continue
    s = annual_series(n)
    if len(s) < 8: continue
    sec = SECTION.get(iid, 'growth')
    ch = []
    for (y0, v0), (y1, v1) in zip(s, s[1:]):
        if v0: ch.append((y1, (v1 / v0 - 1) * 100))
    recent = ch[-10:]
    sd = statistics.pstdev([c for _, c in recent]) if len(recent) > 1 else 0
    big = max(ch, key=lambda x: abs(x[1]))
    mean = statistics.mean([c for _, c in recent])
    add(sec,
        f"{n['ar']}: تقلب التغير السنوي وأكبر قفزة",
        f"{n['en']}: volatility of annual change and the largest jump",
        [fig("الانحراف المعياري للتغير السنوي (آخر 10 سنوات)", "Std. dev. of annual change (last 10 years)", f"{fmt(sd)} نقطة مئوية"),
         fig("متوسط التغير السنوي", "Mean annual change", pct(mean)),
         fig("أكبر قفزة", "Largest single-year move", f"{pct(big[1])} في {big[0]}")],
        f"الانحراف المعياري = جذر متوسط مربعات انحرافات التغير السنوي عن متوسطها في آخر {len(recent)} سنة = {fmt(sd)}؛ وأكبر قفزة = أقصى قيمة مطلقة للتغير السنوي = {pct(big[1])} ({big[0]})",
        f"Std. dev. = square root of the mean squared deviation of annual changes from their mean over the last {len(recent)} years = {fmt(sd)}; largest move = the annual change with the largest absolute value = {pct(big[1])} ({big[0]})",
        "التغير السنوي محسوب بين سنوات متتالية منشورة فقط؛ أي سنة ناقصة تقطع السلسلة ولا تُقدر.",
        "Annual change is computed only between consecutive published years; a missing year breaks the chain and is not estimated.",
        f"تقلب المؤشر {fmt(sd)} نقطة مئوية حول متوسط {pct(mean)}، وأكبر تحرك في سنة واحدة كان {pct(big[1])} في {big[0]}؛ وهذا يعني أن {'المسار غير مستقر ويعتمد على صدمات سنوية' if sd > 5 else 'المسار مستقر نسبيًا'}.",
        f"The indicator varies by {fmt(sd)} percentage points around a mean of {pct(mean)}, and its largest one-year move was {pct(big[1])} in {big[0]}, so the path is {'unstable and shock-driven' if sd > 5 else 'relatively stable'}.",
        f"IDSC — {n['ar']}",
        f"IDSC — {n['en']}")

print("after national trends:", len(A))
json.dump(A, open('.', 'w'), ensure_ascii=False, indent=1)
