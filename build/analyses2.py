# -*- coding: utf-8 -*-
import json, statistics, collections, math
S = json.load(open('.'))
A = json.load(open('.'))
NAT = {n['id']: n for n in S['national']}
GOV = S['gov']; GOVPOP = S['govpop']; INTL = S['intl']

def fmt(x, d=1):
    if x is None: return '—'
    return f"{x:,.0f}" if abs(x) >= 1000 else f"{x:,.{d}f}"
def pct(x, d=1):
    return '—' if x is None else f"{x:+.{d}f}%"
def fig(la, le, v, na='', ne=''):
    return {"l": {"ar": la, "en": le}, "v": v, "n": {"ar": na, "en": ne}}
def add(section, ta, te, figs, fa, fe, aa, ae, ca, ce, sa, se):
    A.append({"id": len(A) + 1, "section": section, "t": {"ar": ta, "en": te}, "figs": figs,
              "f": {"ar": fa, "en": fe}, "a": {"ar": aa, "en": ae}, "c": {"ar": ca, "en": ce},
              "s": {"ar": sa, "en": se}})

def series(nid, key):
    n = NAT.get(nid)
    if not n: return []
    out = {}
    for r in n['series'].get(key) or []:
        if r['v'] is not None and r['d']:
            out[int(r['d'][:4])] = (r['v'], r['u'])
    return sorted((y, v, u) for y, (v, u) in out.items())

def val_at(nid, key, year):
    for y, v, u in series(nid, key):
        if y == year: return v
    return None

def to_bn(v, u):
    if v is None: return None
    if 'Million' in u: return v / 1000.0
    if 'Thousand' in u: return v / 1e6
    return v

# 1 credit to deposits
cr = series(879, 'fiscal'); dp = series(864, 'fiscal')
if cr and dp:
    y = min(cr[-1][0], dp[-1][0])
    c = to_bn(val_at(879, 'fiscal', y), 'Billion L.E'); d = to_bn(val_at(864, 'fiscal', y), 'Billion L.E')
    y0 = y - 5
    c0 = to_bn(val_at(879, 'fiscal', y0), 'Billion L.E'); d0 = to_bn(val_at(864, 'fiscal', y0), 'Billion L.E')
    r = c / d * 100 if d else None; r0 = c0 / d0 * 100 if d0 and c0 else None
    add('money', "نسبة الائتمان المحلي إلى الودائع", "Domestic credit relative to bank deposits",
        [fig("الائتمان المحلي", "Domestic credit", f"{fmt(c)} مليار جنيه ({y})"),
         fig("الودائع", "Deposits", f"{fmt(d)} مليار جنيه ({y})"),
         fig("النسبة", "Ratio", f"{fmt(r)}%"),
         fig("النسبة قبل 5 سنوات", "Ratio five years earlier", f"{fmt(r0)}% ({y0})")],
        f"النسبة = (الائتمان ÷ الودائع) × 100 = ({fmt(c)} ÷ {fmt(d)}) × 100 = {fmt(r)}%؛ وقبل خمس سنوات = ({fmt(c0)} ÷ {fmt(d0)}) × 100 = {fmt(r0)}%",
        f"Ratio = (credit ÷ deposits) × 100 = ({fmt(c)} ÷ {fmt(d)}) × 100 = {fmt(r)}%; five years earlier = ({fmt(c0)} ÷ {fmt(d0)}) × 100 = {fmt(r0)}%",
        "الائتمان بخلاف البنك المركزي، والقيم محوّلة إلى مليار جنيه من الوحدة المنشورة في السلسلة السنوية.",
        "Credit excludes the central bank; values converted to billion pounds from the unit published in the annual series.",
        f"البنوك تقرض {fmt(r)}% مما تجمعه من ودائع، {'أعلى' if (r0 is not None and r > r0) else 'أقل'} من {fmt(r0)}% قبل خمس سنوات؛ أي أن {'الوساطة المالية تتوسع أسرع من قاعدة الودائع' if (r0 is not None and r > r0) else 'نمو الودائع يسبق نمو الائتمان'}.",
        f"Banks lend {fmt(r)}% of what they collect in deposits, {'above' if (r0 is not None and r > r0) else 'below'} the {fmt(r0)}% of five years earlier, meaning {'financial intermediation is expanding faster than the deposit base' if (r0 is not None and r > r0) else 'deposits are growing faster than credit'}.",
        "IDSC — الائتمان المحلي والودائع (البنك المركزي)، السنوي المالي", "IDSC — domestic credit and deposits (Central Bank), fiscal year")

# 2 services balance
rec = series(724, 'fiscal'); pay = series(737, 'fiscal')
if rec and pay:
    y = min(rec[-1][0], pay[-1][0])
    r = val_at(724, 'fiscal', y); p = val_at(737, 'fiscal', y)
    y0 = y - 10
    r0 = val_at(724, 'fiscal', y0); p0 = val_at(737, 'fiscal', y0)
    add('external', "ميزان الخدمات: الفرق بين المتحصلات والمدفوعات", "Services balance: receipts minus payments",
        [fig("المتحصلات", "Receipts", f"{fmt(r)} مليون دولار ({y})"),
         fig("المدفوعات", "Payments", f"{fmt(p)} مليون دولار ({y})"),
         fig("الصافي", "Balance", f"{fmt(r - p)} مليون دولار"),
         fig("الصافي قبل 10 سنوات", "Balance ten years earlier", f"{fmt(r0 - p0)} مليون دولار ({y0})")],
        f"الصافي = المتحصلات − المدفوعات = {fmt(r)} − {fmt(p)} = {fmt(r - p)} مليون دولار؛ وقبل عشر سنوات = {fmt(r0)} − {fmt(p0)} = {fmt(r0 - p0)}",
        f"Balance = receipts − payments = {fmt(r)} − {fmt(p)} = {fmt(r - p)} million USD; ten years earlier = {fmt(r0)} − {fmt(p0)} = {fmt(r0 - p0)}",
        "المتحصلات والمدفوعات من ميزان المدفوعات بالعملة الدولارية كما نشرها البنك المركزي، دون تعديل.",
        "Receipts and payments are the balance-of-payments dollar figures as published by the central bank, unadjusted.",
        f"قطاع الخدمات {'يولد فائضًا' if r > p else 'يسجل عجزًا'} قدره {fmt(abs(r - p))} مليون دولار في {y}، مقابل {fmt(abs(r0 - p0))} قبل عشر سنوات؛ أي أن {'الفائض اتسع' if (r - p) > (r0 - p0) else 'الفائض تقلص أو تحول إلى عجز'}.",
        f"Services {'run a surplus' if r > p else 'run a deficit'} of {fmt(abs(r - p))} million USD in {y}, against {fmt(abs(r0 - p0))} ten years earlier, so the balance {'widened' if (r - p) > (r0 - p0) else 'narrowed or turned negative'}.",
        "IDSC — متحصلات ومدفوعات الخدمات، ميزان المدفوعات", "IDSC — services receipts and payments, balance of payments")

# 3 Suez share of services receipts
if rec:
    y = rec[-1][0]
    sz = val_at(1360, 'fiscal', y)
    rr = val_at(724, 'fiscal', y)
    if sz and rr:
        share = sz * 1000 / rr * 100
        add('external', "حصة قناة السويس من متحصلات الخدمات", "Suez Canal share of services receipts",
            [fig("متحصلات القناة", "Canal receipts", f"{fmt(sz)} مليار دولار ({y})"),
             fig("متحصلات الخدمات", "Services receipts", f"{fmt(rr)} مليون دولار ({y})"),
             fig("الحصة", "Share", f"{fmt(share)}%")],
            f"الحصة = (متحصلات القناة × 1000 ÷ متحصلات الخدمات) × 100 = ({fmt(sz)} × 1000 ÷ {fmt(rr)}) × 100 = {fmt(share)}%",
            f"Share = (canal receipts × 1000 ÷ services receipts) × 100 = ({fmt(sz)} × 1000 ÷ {fmt(rr)}) × 100 = {fmt(share)}%",
            "متحصلات القناة بالدولار من ميزان المدفوعات، ومتحصلات الخدمات بالمليون دولار؛ التحويل إلى نفس الوحدة قبل القسمة.",
            "Canal receipts in USD billions and services receipts in USD millions; converted to the same unit before dividing.",
            f"قناة السويس وحدها تمثل {fmt(share)}% من متحصلات خدمات مصر في {y}، وهو ما يجعل ميزان الخدمات حساسًا لأي تعطل في الملاحة.",
            f"The Suez Canal alone accounts for {fmt(share)}% of Egypt's services receipts in {y}, which makes the services balance sensitive to any disruption in navigation.",
            "IDSC — متحصلات قناة السويس ومتحصلات الخدمات", "IDSC — Suez Canal receipts and services receipts")

# 4 reserves cover
res = series(899, 'monthly'); cov = series(1240, 'fiscal'); exp = series(1362, 'quarterly')
if res and cov:
    y = cov[-1][0]
    r = res[-1][1]
    ex = None
    for yy, v, u in exp:
        if yy == y: ex = v
    c = val_at(1240, 'fiscal', y)
    if ex and c:
        imports = ex / (c / 100.0)
        months = r * 1000 / (imports / 12.0)
        add('external', "غطاء الاحتياطي من الواردات بالأشهر", "Reserve cover of imports in months",
            [fig("الاحتياطي", "Reserves", f"{fmt(r)} مليار دولار ({res[-1][0]})"),
             fig("الصادرات السلعية", "Merchandise exports", f"{fmt(ex)} مليون دولار ({y})"),
             fig("نسبة تغطية الصادرات للواردات", "Export/import coverage", f"{fmt(c)}%"),
             fig("الواردات المشتقة", "Implied imports", f"{fmt(imports)} مليون دولار"),
             fig("الغطاء", "Cover", f"{fmt(months)} شهر")],
            f"الواردات = الصادرات ÷ (نسبة التغطية ÷ 100) = {fmt(ex)} ÷ ({fmt(c)} ÷ 100) = {fmt(imports)} مليون دولار؛ والغطاء = (الاحتياطي × 1000) ÷ (الواردات ÷ 12) = ({fmt(r)} × 1000) ÷ ({fmt(imports)} ÷ 12) = {fmt(months)} شهر",
            f"Imports = exports ÷ (coverage ÷ 100) = {fmt(ex)} ÷ ({fmt(c)} ÷ 100) = {fmt(imports)} million USD; cover = (reserves × 1000) ÷ (imports ÷ 12) = ({fmt(r)} × 1000) ÷ ({fmt(imports)} ÷ 12) = {fmt(months)} months",
            "الواردات غير منشورة كسلسلة مباشرة في هذه البيانات، فاشتُقت من الصادرات ونسبة التغطية؛ الافتراض أن النسبتين من نفس السنة ومن نفس التعريف.",
            "Imports are not published as a series in this dataset, so they are derived from exports and the coverage ratio; this assumes both refer to the same year and definition.",
            f"الاحتياطي يغطي {fmt(months)} شهرًا من الواردات المشتقة، {'وهو أعلى من المعيار الشائع لثلاثة أشهر' if months > 3 else 'وهو أقل من المعيار الشائع لثلاثة أشهر'}.",
            f"Reserves cover {fmt(months)} months of implied imports, {'above the common three-month benchmark' if months > 3 else 'below the common three-month benchmark'}.",
            "IDSC — الاحتياطي، الصادرات السلعية، نسبة التغطية", "IDSC — reserves, merchandise exports, coverage ratio")

# 5 external debt / reserves
dbt = series(822, 'quarterly')
if dbt and res:
    d = dbt[-1][1]; r = res[-1][1]
    ratio = d / r
    add('external', "الدين الخارجي مقارنة بالاحتياطي", "External debt against reserves",
        [fig("الدين الخارجي", "External debt", f"{fmt(d)} مليار دولار ({dbt[-1][0]})"),
         fig("الاحتياطي", "Reserves", f"{fmt(r)} مليار دولار ({res[-1][0]})"),
         fig("المضاعف", "Multiple", f"{fmt(ratio)} مرة")],
        f"المضاعف = الدين ÷ الاحتياطي = {fmt(d)} ÷ {fmt(r)} = {fmt(ratio)} مرة",
        f"Multiple = debt ÷ reserves = {fmt(d)} ÷ {fmt(r)} = {fmt(ratio)}x",
        "الدين الخارجي إجمالي كما نشر، والاحتياطي صافي لدى البنك المركزي؛ الربعان قد يختلفان بفارق شهر.",
        "Debt is the published gross external debt and reserves are the central bank's net figure; the two observations may differ by a month.",
        f"الدين الخارجي يعادل {fmt(ratio)} ضعف الاحتياطي، أي أن {'الاحتياطي يغطي جزءًا محدودًا من الدين' if ratio > 2 else 'الاحتياطي يغطي نسبة معتبرة من الدين'}.",
        f"External debt equals {fmt(ratio)}x reserves, so reserves {'cover only part of the debt' if ratio > 2 else 'cover a sizeable share of the debt'}.",
        "IDSC — الدين الخارجي، الاحتياطي", "IDSC — external debt, reserves")

# 6 FX sources
y = None
for cand in (1107, 1360, 900):
    s = series(cand, 'fiscal')
    if s: y = s[-1][0] if y is None else min(y, s[-1][0])
if y:
    rem = val_at(1107, 'fiscal', y); sz = val_at(1360, 'fiscal', y); fdi = val_at(900, 'fiscal', y)
    if rem and sz and fdi:
        tot = rem + sz + fdi
        add('external', "مصادر النقد الأجنبي الثلاثة: التحويلات والقناة والاستثمار المباشر", "Three foreign-currency sources: remittances, the canal, and FDI",
            [fig("تحويلات المصريين", "Remittances", f"{fmt(rem)} مليار دولار ({y})"),
             fig("قناة السويس", "Suez Canal", f"{fmt(sz)} مليار دولار ({y})"),
             fig("الاستثمار الأجنبي المباشر", "FDI", f"{fmt(fdi)} مليار دولار ({y})"),
             fig("حصة التحويلات من الثلاثة", "Remittances' share of the three", f"{fmt(rem / tot * 100)}%")],
            f"حصة التحويلات = التحويلات ÷ (التحويلات + القناة + الاستثمار المباشر) × 100 = {fmt(rem)} ÷ ({fmt(rem)} + {fmt(sz)} + {fmt(fdi)}) × 100 = {fmt(rem / tot * 100)}%",
            f"Remittances' share = remittances ÷ (remittances + canal + FDI) × 100 = {fmt(rem)} ÷ ({fmt(rem)} + {fmt(sz)} + {fmt(fdi)}) × 100 = {fmt(rem / tot * 100)}%",
            "المقارنة بين ثلاثة تدفقات منشورة بنفس الوحدة (مليار دولار) لنفس السنة المالية؛ لا تُجمع تدفقات بسنوات مختلفة.",
            "Comparison of three flows published in the same unit (USD billions) for the same fiscal year; flows from different years are never added.",
            f"التحويلات أكبر مصدر من الثلاثة بحصة {fmt(rem / tot * 100)}%، تليها {'القناة' if sz > fdi else 'الاستثمار المباشر'}؛ وتركّز مصر على ثلاثة مصادر يجعل الحساب الجاري حساسًا لصدمة في أي منها.",
            f"Remittances are the largest of the three at {fmt(rem / tot * 100)}%, followed by {'the canal' if sz > fdi else 'FDI'}; concentrating on three sources leaves the current account exposed to a shock in any one of them.",
            "IDSC — التحويلات، قناة السويس، الاستثمار الأجنبي المباشر", "IDSC — remittances, Suez Canal, FDI")

# 7 unemployment consistency
ur = series(505, 'annual'); lf = series(471, 'annual'); un = series(395, 'annual')
if ur and lf and un:
    y = min(ur[-1][0], lf[-1][0], un[-1][0])
    rate = val_at(505, 'annual', y); force = val_at(471, 'annual', y); unemp = val_at(395, 'annual', y)
    implied = force * rate / 100
    diff = abs(implied - unemp) / unemp * 100
    add('labour', "اتساق معدل البطالة مع قوة العمل والمتعطلين", "Does the unemployment rate reconcile with the labour force and the unemployed?",
        [fig("معدل البطالة", "Unemployment rate", f"{fmt(rate)}% ({y})"),
         fig("قوة العمل", "Labour force", f"{fmt(force)} مليون"),
         fig("المتعطلون المنشورون", "Published unemployed", f"{fmt(unemp)} مليون"),
         fig("المتعطلون المحسوبون", "Implied unemployed", f"{fmt(implied)} مليون"),
         fig("فرق الاتساق", "Reconciliation gap", f"{fmt(diff)}%")],
        f"المتعطلون المحسوبون = قوة العمل × (المعدل ÷ 100) = {fmt(force)} × ({fmt(rate)} ÷ 100) = {fmt(implied)} مليون؛ والفرق = |{fmt(implied)} − {fmt(unemp)}| ÷ {fmt(unemp)} × 100 = {fmt(diff)}%",
        f"Implied unemployed = labour force × (rate ÷ 100) = {fmt(force)} × ({fmt(rate)} ÷ 100) = {fmt(implied)} million; gap = |{fmt(implied)} − {fmt(unemp)}| ÷ {fmt(unemp)} × 100 = {fmt(diff)}%",
        "المعدل والقوة والمتعطلون من نفس السنة ومن نفس المسح؛ الفرق المقبول ناتج عن التقريب في نشر المعدل.",
        "Rate, labour force and unemployed come from the same year and survey; an accepted gap comes from rounding in the published rate.",
        f"الأرقام {'متسقة' if diff < 3 else 'غير متسقة تمامًا'} بفارق {fmt(diff)}%، {'وهو ما يؤكد أن المعدل محسوب على نفس تعريف قوة العمل' if diff < 3 else 'وهو ما يستدعي الحذر عند استخدام المعدل منفردًا'}.",
        f"The figures {'reconcile' if diff < 3 else 'do not fully reconcile'}, with a {fmt(diff)}% gap, {'confirming the rate uses the same labour-force definition' if diff < 3 else 'so the rate should be used with care on its own'}.",
        "IDSC — معدل البطالة، قوة العمل، المتعطلون", "IDSC — unemployment rate, labour force, unemployed")

# 8 labour force vs employment
if lf:
    y = lf[-1][0]
    f1 = val_at(471, 'annual', y); e1 = val_at(405, 'annual', y)
    f0 = val_at(471, 'annual', y - 5); e0 = val_at(405, 'annual', y - 5)
    if all(v is not None for v in (f1, e1, f0, e0)):
        gf = (f1 / f0 - 1) * 100; ge = (e1 / e0 - 1) * 100
        add('labour', "قوة العمل مقابل المشتغلين: من يستوعب النمو؟", "Labour force against the employed: who absorbs the growth?",
            [fig("نمو قوة العمل (5 سنوات)", "Labour force growth (5 years)", pct(gf)),
             fig("نمو المشتغلين (5 سنوات)", "Employment growth (5 years)", pct(ge)),
             fig("الفارق", "Gap", f"{fmt(gf - ge)} نقطة مئوية")],
            f"نمو قوة العمل = ({fmt(f1)} ÷ {fmt(f0)} − 1) × 100 = {pct(gf)}؛ ونمو المشتغلين = ({fmt(e1)} ÷ {fmt(e0)} − 1) × 100 = {pct(ge)}؛ والفارق = {fmt(gf - ge)}",
            f"Labour force growth = ({fmt(f1)} ÷ {fmt(f0)} − 1) × 100 = {pct(gf)}; employment growth = ({fmt(e1)} ÷ {fmt(e0)} − 1) × 100 = {pct(ge)}; gap = {fmt(gf - ge)}",
            "السنتان منشورتان بنفس التعريف (15 سنة فأكثر)، والفارق مؤشر على ضغط سوق العمل لا على مستوى البطالة نفسه.",
            "Both years use the same 15+ definition; the gap signals pressure on the labour market rather than the level of unemployment itself.",
            f"قوة العمل تنمو أسرع من التشغيل بفارق {fmt(gf - ge)} نقطة مئوية، أي أن {'الاقتصاد لا يخلق وظائف بمعدل دخول الشباب إلى السوق' if gf > ge else 'التشغيل ينمو أسرع من المعروض من العمالة'}.",
            f"The labour force grows faster than employment by {fmt(gf - ge)} points, meaning {'the economy is not creating jobs at the rate young people enter the market' if gf > ge else 'employment is growing faster than labour supply'}.",
            "IDSC — قوة العمل والمشتغلون", "IDSC — labour force and employed persons")

# 9 class density
st = series(346, 'school_year'); cl = series(376, 'school_year'); dn = series(493, 'school_year')
if st and cl and dn:
    y = min(st[-1][0], cl[-1][0], dn[-1][0])
    s1 = val_at(346, 'school_year', y); c1 = val_at(376, 'school_year', y); d1 = val_at(493, 'school_year', y)
    calc = s1 * 1e6 / (c1 * 1000)
    add('edu', "كثافة الفصل: هل تتسق مع عدد التلاميذ والفصول؟", "Class density: does it reconcile with students and classrooms?",
        [fig("التلاميذ", "Students", f"{fmt(s1)} مليون ({y})"),
         fig("الفصول", "Classrooms", f"{fmt(c1)} ألف فصل"),
         fig("الكثافة المنشورة", "Published density", f"{fmt(d1)} تلميذ/فصل"),
         fig("الكثافة المحسوبة", "Computed density", f"{fmt(calc)} تلميذ/فصل")],
        f"الكثافة = (التلاميذ × 1,000,000) ÷ (الفصول × 1000) = ({fmt(s1)} × 1,000,000) ÷ ({fmt(c1)} × 1000) = {fmt(calc)} تلميذ لكل فصل؛ مقابل {fmt(d1)} منشورة",
        f"Density = (students × 1,000,000) ÷ (classrooms × 1000) = ({fmt(s1)} × 1,000,000) ÷ ({fmt(c1)} × 1000) = {fmt(calc)} students per class, against {fmt(d1)} published",
        "السنة الدراسية نفسها للمؤشرات الثلاثة، والفصول تشمل التعليم قبل الجامعي بمراحله.",
        "Same school year for all three indicators; classrooms cover all pre-university stages.",
        f"الكثافة المحسوبة {fmt(calc)} تقترب من المنشورة {fmt(d1)}، {'وهو ما يؤكد اتساق البيانات' if abs(calc - d1) < 3 else 'وهو فارق يستدعي مراجعة تعريف الفصول'}؛ وأي زيادة في التلاميذ دون فصول ترفع الكثافة مباشرة.",
        f"The computed density of {fmt(calc)} is close to the published {fmt(d1)}, {'confirming the data are consistent' if abs(calc - d1) < 3 else 'a gap that warrants checking the classroom definition'}; any rise in students without new classrooms raises density one-for-one.",
        "IDSC — التلاميذ، الفصول، كثافة الفصل", "IDSC — students, classrooms, class density")

# 10 teachers per school
sch = series(398, 'school_year'); tea = series(400, 'school_year')
if sch and tea:
    y = min(sch[-1][0], tea[-1][0])
    s1 = val_at(398, 'school_year', y); t1 = val_at(400, 'school_year', y)
    per = t1 / s1
    add('edu', "عدد المدرسين لكل مدرسة", "Teachers per school",
        [fig("المدارس", "Schools", f"{fmt(s1)} ألف ({y})"),
         fig("المدرسون", "Teachers", f"{fmt(t1)} ألف"),
         fig("مدرسون لكل مدرسة", "Teachers per school", f"{fmt(per)}")],
        f"المدرسون لكل مدرسة = المدرسين ÷ المدارس = {fmt(t1)} ÷ {fmt(s1)} = {fmt(per)}",
        f"Teachers per school = teachers ÷ schools = {fmt(t1)} ÷ {fmt(s1)} = {fmt(per)}",
        "المدارس والمدرسون من نفس السنة الدراسية، وكلاهما بالألف.",
        "Schools and teachers are from the same school year, both in thousands.",
        f"كل مدرسة يعمل بها {fmt(per)} مدرسًا في المتوسط؛ و{'ارتفاع' if per > 15 else 'انخفاض'} هذا المتوسط يعني {'مدارس أكبر أو تعدد الفترات' if per > 15 else 'مدارس أصغر أو نقصًا في هيئة التدريس'}.",
        f"Each school has {fmt(per)} teachers on average; a {'high' if per > 15 else 'low'} figure implies {'larger schools or multi-shift operation' if per > 15 else 'smaller schools or a shortage of teaching staff'}.",
        "IDSC — المدارس والمدرسون", "IDSC — schools and teachers")

# 11 investment rate vs growth
inv = series(1173, 'fiscal'); gr = series(1359, 'fiscal')
if inv and gr:
    pairs = [(y, v) for y, v, u in inv if any(g[0] == y for g in gr)]
    gv = {y: v for y, v, u in gr}
    if len(pairs) > 8:
        xs = [p[1] for p in pairs]; ys = [gv[p[0]] for p in pairs]
        mx = statistics.mean(xs); my = statistics.mean(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
        r = num / den if den else 0
        add('growth', "العلاقة بين معدل الاستثمار ونمو الناتج", "The link between the investment rate and GDP growth",
            [fig("عدد السنوات المشتركة", "Overlapping years", str(len(pairs))),
             fig("معامل الارتباط", "Correlation coefficient", f"{fmt(r, 2)}"),
             fig("متوسط معدل الاستثمار", "Mean investment rate", f"{fmt(mx)}%"),
             fig("متوسط النمو", "Mean growth", f"{fmt(my)}%")],
            f"معامل الارتباط = Σ(س−م̄س)(ص−م̄ص) ÷ √(Σ(س−م̄س)² × Σ(ص−م̄ص)²) على {len(pairs)} سنة مشتركة = {fmt(r, 2)}",
            f"Correlation = Σ(x−x̄)(y−ȳ) ÷ √(Σ(x−x̄)² × Σ(y−ȳ)²) over {len(pairs)} overlapping years = {fmt(r, 2)}",
            "الارتباط لا يعني السببية، والنمو هنا حقيقي بينما معدل الاستثمار بالأسعار الجارية؛ يُقرأ الاتجاه فقط.",
            "Correlation is not causation; growth here is real while the investment rate is at current prices, so only the direction is read.",
            f"الارتباط {fmt(r, 2)} يعني أن {'الاستثمار الأعلى يرتبط بنمو أعلى' if r > 0.3 else ('علاقة ضعيفة أو معدومة بين الاستثمار والنمو في هذه الفترة' if abs(r) <= 0.3 else 'علاقة عكسية غير متوقعة')}.",
            f"A correlation of {fmt(r, 2)} means {'higher investment goes with higher growth' if r > 0.3 else ('little or no relationship between investment and growth in this period' if abs(r) <= 0.3 else 'an unexpected inverse relationship')}.",
            "IDSC — معدل الاستثمار، معدل النمو الحقيقي", "IDSC — investment rate, real growth rate")

# 12 fiscal balance as % of GDP
fb = series(861, 'fiscal'); pc = series(1153, 'quarterly'); pop = series(353, 'annual')
if fb and pc and pop:
    y = fb[-1][0]
    f = val_at(861, 'fiscal', y)
    p = None
    for yy, v, u in pc:
        if yy == y: p = v
    n = val_at(353, 'annual', y)
    if f and p and n:
        gdp = p * n / 1000.0  # thousand LE per capita * thousand persons = million LE /1000 = billion
        share = f / gdp * 100
        add('growth', "عجز الموازنة كنسبة من الناتج المحلي", "The budget balance as a share of GDP",
            [fig("الميزان النقدي", "Fiscal balance", f"{fmt(f)} مليار جنيه ({y})"),
             fig("الناتج المحلي المشتق", "Implied GDP", f"{fmt(gdp)} مليار جنيه"),
             fig("النسبة", "Share", f"{fmt(share)}%")],
            f"الناتج = نصيب الفرد × السكان = {fmt(p)} ألف جنيه × {fmt(n)} ألف نسمة ÷ 1000 = {fmt(gdp)} مليار جنيه؛ والنسبة = ({fmt(f)} ÷ {fmt(gdp)}) × 100 = {fmt(share)}%",
            f"GDP = GDP per capita × population = {fmt(p)} thousand LE × {fmt(n)} thousand persons ÷ 1000 = {fmt(gdp)} billion LE; share = ({fmt(f)} ÷ {fmt(gdp)}) × 100 = {fmt(share)}%",
            "الناتج مشتق من نصيب الفرد والسكان، وليس منشورًا مباشرة في هذه البيانات؛ ويُستخدم للتقدير فقط.",
            "GDP is derived from GDP per capita and population, not published directly in this dataset, and is used for scale only.",
            f"الميزان النقدي يعادل {fmt(share)}% من الناتج المشتق في {y}، {'وهو عجز كبير يحتاج تمويلًا سنويًا' if share < 0 else 'وهو فائض'}.",
            f"The fiscal balance equals {fmt(share)}% of implied GDP in {y}, {'a large deficit that needs annual financing' if share < 0 else 'a surplus'}.",
            "IDSC — الميزان النقدي، نصيب الفرد، السكان", "IDSC — fiscal balance, GDP per capita, population")

print("after cross:", len(A))
json.dump(A, open('.', 'w'), ensure_ascii=False, indent=1)
