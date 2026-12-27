# -*- coding: utf-8 -*-
import json, statistics, collections, math
S = json.load(open('.'))
A = json.load(open('.'))
NAT = {n['id']: n for n in S['national']}
GOV = S['gov']; GOVPOP = S['govpop']; INTL = S['intl']

# drop the weakest qualitative analysis
A = [a for a in A if 'الفجوة بين مصر وأفضل دولة عربية' not in a['t']['ar']]

def fmt(x, d=1):
    if x is None: return '—'
    return f"{x:,.0f}" if abs(x) >= 1000 else f"{x:,.{d}f}"
def pct(x, d=1):
    return '—' if x is None else f"{x:+.{d}f}%"
def fig(la, le, v, na='', ne=''):
    return {"l": {"ar": la, "en": le}, "v": v, "n": {"ar": na, "en": ne}}
def add(section, ta, te, figs, fa, fe, aa, ae, ca, ce, sa, se):
    A.append({"id": 0, "section": section, "t": {"ar": ta, "en": te}, "figs": figs,
              "f": {"ar": fa, "en": fe}, "a": {"ar": aa, "en": ae}, "c": {"ar": ca, "en": ce},
              "s": {"ar": sa, "en": se}})

def ser(nid, key):
    n = NAT.get(nid)
    if not n: return []
    out = {}
    for r in n['series'].get(key) or []:
        if r['v'] is not None and r['d']:
            out[int(r['d'][:4])] = r['v']
    return sorted(out.items())

# money: growth of deposits and credit
for nid, key, lab_ar, lab_en in ((864, 'fiscal', 'الودائع', 'Bank deposits'),
                                 (879, 'fiscal', 'الائتمان المحلي', 'Domestic credit'),
                                 (782, 'fiscal', 'التسهيلات الائتمانية', 'Credit facilities')):
    s = ser(nid, key)
    if len(s) < 8: continue
    y1, v1 = s[-1]; y0, v0 = s[max(0, len(s) - 11)]
    g = ((v1 / v0) ** (1 / (y1 - y0)) - 1) * 100 if v0 else None
    add('money', f"{lab_ar}: معدل النمو السنوي المركب", f"{lab_en}: compound annual growth",
        [fig("القيمة الأحدث", "Latest", f"{fmt(v1)} ({y1})"),
         fig("قيمة الأساس", "Baseline", f"{fmt(v0)} ({y0})"),
         fig("عدد السنوات", "Years", str(y1 - y0)),
         fig("النمو السنوي المركب", "CAGR", pct(g))],
        f"المعدل = (({fmt(v1)} ÷ {fmt(v0)})^(1÷{y1 - y0}) − 1) × 100 = {pct(g)}",
        f"CAGR = (({fmt(v1)} ÷ {fmt(v0)})^(1÷{y1 - y0}) − 1) × 100 = {pct(g)}",
        "السلسلة السنوية المالية بوحدتها المنشورة، دون تعديل التضخم؛ فالنمو اسمي.",
        "The fiscal-year series in its published unit, without inflation adjustment, so the growth is nominal.",
        f"{lab_en} نما {pct(g)} سنويًا في المتوسط بين {y0} و{y1}، أي أن القاعدة {'تتضاعف كل ' + str(int(70 / g) if g and g > 0 else '—') + ' سنة تقريبًا' if g and g > 0 else 'تنكمش'}.",
        f"{lab_en} grew {pct(g)} a year on average between {y0} and {y1}, so the base {'doubles roughly every ' + str(int(70 / g) if g and g > 0 else '—') + ' years' if g and g > 0 else 'is shrinking'}.",
        f"IDSC — {lab_ar}", f"IDSC — {lab_en}")

# liquidity ratio trend
s = ser(1222, 'fiscal')
if s:
    y1, v1 = s[-1]; y0, v0 = s[max(0, len(s) - 11)]
    add('money', "السيولة المحلية كنسبة من الناتج: الاتجاه", "Domestic liquidity as a share of GDP: the trend",
        [fig("النسبة الأحدث", "Latest", f"{fmt(v1)}% ({y1})"),
         fig("قبل 10 سنوات", "Ten years earlier", f"{fmt(v0)}% ({y0})"),
         fig("التغير", "Change", f"{fmt(v1 - v0)} نقطة مئوية")],
        f"التغير = النسبة الأحدث − النسبة الأقدم = {fmt(v1)} − {fmt(v0)} = {fmt(v1 - v0)} نقطة مئوية",
        f"Change = latest − earlier = {fmt(v1)} − {fmt(v0)} = {fmt(v1 - v0)} percentage points",
        "النسبة منشورة كنسبة من الناتج بالأسعار الجارية، لذا تتأثر بالتضخم وبسعر الصرف.",
        "The ratio is published against GDP at current prices, so it is affected by inflation and the exchange rate.",
        f"السيولة {'ارتفعت' if v1 > v0 else 'انخفضت'} من {fmt(v0)}% إلى {fmt(v1)}% من الناتج، ما يعني أن {'الجهاز المصرفي يتعمق أسرع من الاقتصاد' if v1 > v0 else 'نمو الناتج سبق نمو الودائع'}.",
        f"Liquidity {'rose' if v1 > v0 else 'fell'} from {fmt(v0)}% to {fmt(v1)}% of GDP, meaning {'the banking system is deepening faster than the economy' if v1 > v0 else 'GDP grew faster than deposits'}.",
        "IDSC — نسبة السيولة المحلية للناتج", "IDSC — domestic liquidity as a share of GDP")

# banks count
s = ser(937, 'fiscal')
if s:
    y1, v1 = s[-1]; y0, v0 = s[0]
    add('money', "عدد البنوك العاملة: هل تغيّر الهيكل؟", "Number of operating banks: did the structure change?",
        [fig("أول سنة", "First year", f"{fmt(v0)} بنك ({y0})"),
         fig("آخر سنة", "Last year", f"{fmt(v1)} بنك ({y1})"),
         fig("صافي التغير", "Net change", f"{fmt(v1 - v0)} بنك")],
        f"صافي التغير = {fmt(v1)} − {fmt(v0)} = {fmt(v1 - v0)} بنك على مدى {y1 - y0} سنة",
        f"Net change = {fmt(v1)} − {fmt(v0)} = {fmt(v1 - v0)} banks over {y1 - y0} years",
        "العدد يشمل البنوك العاملة في نهاية السنة المالية، وقد يتغير التعريف مع عمليات الدمج.",
        "The count is of banks operating at fiscal year end and can shift with mergers and definition changes.",
        f"عدد البنوك {'تراجع' if v1 < v0 else 'ارتفع'} من {fmt(v0)} إلى {fmt(v1)}، أي {'اندماج وتركيز أكبر' if v1 < v0 else 'دخول لاعبين جدد'} في القطاع.",
        f"The number of banks {'fell' if v1 < v0 else 'rose'} from {fmt(v0)} to {fmt(v1)}, pointing to {'consolidation' if v1 < v0 else 'new entrants'} in the sector.",
        "IDSC — عدد البنوك العاملة", "IDSC — banks operating in Egypt")

# reserves trough to now
s = [(r['d'], r['v']) for r in NAT[899]['series']['monthly'] if r['v'] is not None]
if s:
    vals = [v for _, v in s]
    imin = vals.index(min(vals))
    dmin, vmin = s[imin]
    dlast, vlast = s[-1]
    add('money', "الاحتياطي: من القاع إلى الآن", "Reserves: from the trough to now",
        [fig("أدنى قيمة", "Lowest", f"{fmt(vmin)} مليار دولار ({dmin[:7]})"),
         fig("أحدث قيمة", "Latest", f"{fmt(vlast)} مليار دولار ({dlast[:7]})"),
         fig("الاستعادة", "Recovery", f"{fmt((vlast / vmin - 1) * 100)}%")],
        f"الاستعادة = (أحدث قيمة ÷ أدنى قيمة − 1) × 100 = ({fmt(vlast)} ÷ {fmt(vmin)} − 1) × 100 = {fmt((vlast / vmin - 1) * 100)}%",
        f"Recovery = (latest ÷ lowest − 1) × 100 = ({fmt(vlast)} ÷ {fmt(vmin)} − 1) × 100 = {fmt((vlast / vmin - 1) * 100)}%",
        "السلسلة الشهرية للاحتياطي الصافي؛ القاع محدد داخل الفترة المنشورة فقط.",
        "The monthly net reserves series; the trough is defined within the published window only.",
        f"الاحتياطي هبط إلى {fmt(vmin)} مليار دولار في {dmin[:7]} ثم عاد إلى {fmt(vlast)} في {dlast[:7]}، أي استعادة {fmt((vlast / vmin - 1) * 100)}% من القاع.",
        f"Reserves fell to {fmt(vmin)} billion USD in {dmin[:7]} and recovered to {fmt(vlast)} by {dlast[:7]}, a {fmt((vlast / vmin - 1) * 100)}% recovery from the trough.",
        "IDSC — صافي الاحتياطيات الدولية", "IDSC — net international reserves")

# remittances last 12 months vs previous 12
s = [(r['d'], r['v']) for r in NAT[1107]['series']['monthly'] if r['v'] is not None]
if len(s) >= 24:
    last12 = sum(v for _, v in s[-12:]); prev12 = sum(v for _, v in s[-24:-12])
    ch = (last12 / prev12 - 1) * 100
    add('external', "تحويلات المصريين: آخر 12 شهرًا مقابل الاثني عشر السابقة", "Remittances: last 12 months against the previous 12",
        [fig("آخر 12 شهرًا", "Last 12 months", f"{fmt(last12)} مليار دولار"),
         fig("الاثنا عشر السابقة", "Previous 12", f"{fmt(prev12)} مليار دولار"),
         fig("التغير", "Change", pct(ch))],
        f"التغير = (مجموع آخر 12 شهرًا ÷ مجموع الاثني عشر السابقة − 1) × 100 = ({fmt(last12)} ÷ {fmt(prev12)} − 1) × 100 = {pct(ch)}",
        f"Change = (sum of last 12 ÷ sum of previous 12 − 1) × 100 = ({fmt(last12)} ÷ {fmt(prev12)} − 1) × 100 = {pct(ch)}",
        "جمع 12 شهرًا من السلسلة الشهرية جائز لأنه تدفق شهري بنفس الوحدة؛ لا تُجمع قيم مخزون.",
        "Summing 12 months of the monthly series is valid because it is a monthly flow in one unit; stock values are never summed.",
        f"التحويلات {'ارتفعت' if ch > 0 else 'تراجعت'} {pct(ch)} على أساس سنوي متحرك، وهو ما {'يدعم الحساب الجاري' if ch > 0 else 'يضغط على النقد الأجنبي'}.",
        f"Remittances {'rose' if ch > 0 else 'fell'} {pct(ch)} on a rolling-year basis, which {'supports the current account' if ch > 0 else 'presses on foreign exchange'}.",
        "IDSC — تحويلات المصريين بالخارج، شهري", "IDSC — remittances, monthly")

# FDI latest vs 5y average
s = ser(900, 'fiscal')
if len(s) >= 6:
    y1, v1 = s[-1]
    avg = statistics.mean(v for _, v in s[-6:-1])
    add('external', "الاستثمار الأجنبي المباشر مقابل متوسطه لخمس سنوات", "FDI against its five-year average",
        [fig("أحدث سنة", "Latest year", f"{fmt(v1)} مليار دولار ({y1})"),
         fig("متوسط 5 سنوات", "Five-year average", f"{fmt(avg)} مليار دولار"),
         fig("الفارق", "Difference", pct((v1 / avg - 1) * 100) if avg else '—')],
        f"الفارق = (أحدث قيمة ÷ متوسط الخمس سنوات − 1) × 100 = ({fmt(v1)} ÷ {fmt(avg)} − 1) × 100 = {pct((v1 / avg - 1) * 100) if avg else '—'}",
        f"Difference = (latest ÷ five-year average − 1) × 100 = ({fmt(v1)} ÷ {fmt(avg)} − 1) × 100 = {pct((v1 / avg - 1) * 100) if avg else '—'}",
        "المتوسط يشمل السنوات المالية الخمس السابقة للسنة الأحدث فقط، وكلها منشورة.",
        "The average uses only the five fiscal years before the latest, all published.",
        f"الاستثمار المباشر في {y1} {'أعلى' if v1 > avg else 'أقل'} من متوسطه الخمسي بنسبة {pct((v1 / avg - 1) * 100)}, ما يشير إلى {'تدفق استثنائي' if v1 > avg * 1.5 else ('استقرار' if abs(v1 / avg - 1) < 0.2 else 'ضعف نسبي')}.",
        f"FDI in {y1} is {'above' if v1 > avg else 'below'} its five-year average by {pct((v1 / avg - 1) * 100)}, pointing to {'an exceptional inflow' if v1 > avg * 1.5 else ('stability' if abs(v1 / avg - 1) < 0.2 else 'relative weakness')}.",
        "IDSC — صافي الاستثمار الأجنبي المباشر", "IDSC — net FDI")

# governorate per-capita for more indicators
GOV_EN = {
 'محافظة اسوان': 'Aswan', 'محافظة اسيوط': 'Assiut', 'محافظة الاسكندرية': 'Alexandria',
 'محافظة الاسماعيلية': 'Ismailia', 'محافظة الاقصر': 'Luxor', 'محافظة البحرالاحمر': 'Red Sea',
 'محافظة البحيرة': 'Beheira', 'محافظة الجيزة': 'Giza', 'محافظة الدقهلية': 'Dakahlia',
 'محافظة السويس': 'Suez', 'محافظة الشرقية': 'Sharqia', 'محافظة الغربية': 'Gharbia',
 'محافظة الفيوم': 'Fayoum', 'محافظة القاهرة': 'Cairo', 'محافظة القليوبية': 'Qalyubia',
 'محافظة المنوفية': 'Menoufia', 'محافظة المنيا': 'Minya', 'محافظة الوادى الجديد': 'New Valley',
 'محافظة بنى سويف': 'Beni Suef', 'محافظة بورسعيد': 'Port Said', 'محافظة جنوب سيناء': 'South Sinai',
 'محافظة دمياط': 'Damietta', 'محافظة سوهاج': 'Sohag', 'محافظة شمال سيناء': 'North Sinai',
 'محافظة قنا': 'Qena', 'محافظة كفر الشيخ': 'Kafr El Sheikh', 'محافظة مطروح': 'Matrouh',
}
idx = collections.defaultdict(dict); meta = {}
for r in GOV:
    idx[(r['i'], r['y'])][r['g']] = r['v']; meta[r['i']] = (r['ien'], r['sen'], r['sar'])

def years_of(ind): return sorted({y for (i, y) in idx if i == ind})

PERCAP = [('عدد المتاحف', 'museums'), ('عدد الأندية الرياضية', 'sports clubs'),
          ('عدد أقسام الشرطة', 'police divisions'), ('عدد المحاكم', 'courts'),
          ('عدد قصور الثقافة', 'palaces of culture'), ('عدد محطات الرصد البيئى للهواء', 'air monitoring stations'),
          ('عدد دور السينما', 'cinemas'), ('عدد الملاعب الرياضية', 'sports fields'), ('عدد الصالات المغطاة', 'indoor halls')]
for ind, lab in PERCAP:
    ys = years_of(ind)
    if not ys: continue
    y = ys[-1]
    d = idx[(ind, y)]
    rates = {}
    for g, v in d.items():
        p = GOVPOP.get(g, {}).get(str(y))
        if p: rates[g] = v / p * 100000
    if len(rates) < 8: continue
    top = max(rates.items(), key=lambda x: x[1]); low = min(rates.items(), key=lambda x: x[1])
    zeros = sum(1 for v in d.values() if v == 0)
    ien, sen, sar = meta[ind]
    add('gov', f"{ien} لكل 100 ألف نسمة: من يملك ومن يُحرم", f"{ien} per 100,000 people: who has them and who does not",
        [fig("أعلى محافظة", "Highest", f"{GOV_EN.get(top[0], top[0])}: {fmt(top[1])}"),
         fig("أدنى محافظة", "Lowest", f"{GOV_EN.get(low[0], low[0])}: {fmt(low[1])}"),
         fig("عدد المحافظات بصفر", "Governorates with zero", str(zeros)),
         fig("المتوسط", "Mean", f"{fmt(statistics.mean(rates.values()))}")],
        f"المعدل = (العدد ÷ السكان) × 100,000، وأعلى قيمة {fmt(top[1])} في {GOV_EN.get(top[0], top[0])} وأدناها {fmt(low[1])} في {GOV_EN.get(low[0], low[0])}",
        f"Rate = (count ÷ population) × 100,000; the highest is {fmt(top[1])} in {GOV_EN.get(top[0], top[0])} and the lowest {fmt(low[1])} in {GOV_EN.get(low[0], low[0])}",
        f"السكان لسنة {y} من جدول مؤشرات المحافظات؛ و{zeros} محافظة مسجلة صفرًا تعني غياب الخدمة لا نقص بيانات.",
        f"Population is for {y} from the governorate table; {zeros} governorates recorded zero, which means the service is absent, not missing data.",
        f"بعد التقسيم على السكان يظهر أن {zeros} محافظة بلا «{ien}» أصلًا، وأن الفارق بين الأعلى والأدنى {fmt(top[1] / low[1]) if low[1] else '—'} مرة، وهو فارق في الإتاحة لا في الحجم.",
        f"Per person, {zeros} governorates have no '{ien}' at all, and the gap between the highest and lowest is {fmt(top[1] / low[1]) if low[1] else '—'}x, a difference in access rather than in size.",
        f"IDSC — {ien}، سكان المحافظات، {y}", f"IDSC — {ien}, governorate population, {y}")

# count of indicators per governorate (service breadth)
breadth = collections.Counter()
for (i, y), d in idx.items():
    if y == 2019:
        for g, v in d.items():
            breadth[g] += 1
if breadth:
    top = breadth.most_common(3); low = breadth.most_common()[-3:]
    add('gov', "اتساع التغطية: كم مؤشرًا تتوفر له بيانات في كل محافظة؟", "Coverage breadth: how many indicators have data for each governorate?",
        [fig("أعلى تغطية", "Best covered", ', '.join(f"{GOV_EN.get(g, g)}: {c}" for g, c in top)),
         fig("أقل تغطية", "Least covered", ', '.join(f"{GOV_EN.get(g, g)}: {c}" for g, c in low)),
         fig("متوسط المؤشرات", "Mean indicators", f"{fmt(statistics.mean(breadth.values()))}")],
        f"عدد المؤشرات لكل محافظة في سنة 2019 = عدد الصفوف المنشورة لها؛ والمتوسط = المجموع ÷ {len(breadth)} = {fmt(statistics.mean(breadth.values()))}",
        f"Indicators per governorate in 2019 = the published rows for it; mean = total ÷ {len(breadth)} = {fmt(statistics.mean(breadth.values()))}",
        "التغطية تقيس توفر البيانات لا جودة الخدمة، وسنة 2019 هي أكثر السنوات اكتمالًا في الجداول.",
        "Coverage measures data availability, not service quality; 2019 is the most complete year in these tables.",
        f"التغطية تتفاوت بين {min(breadth.values())} و{max(breadth.values())} مؤشرًا للمحافظة، أي أن المقارنة الكاملة بين المحافظات ممكنة فقط على المؤشرات المشتركة.",
        f"Coverage ranges from {min(breadth.values())} to {max(breadth.values())} indicators per governorate, so a full comparison is possible only on the indicators they share.",
        "IDSC — جداول مؤشرات المحافظات، 2019", "IDSC — governorate indicator tables, 2019")

# excluded indicators analysis
ex = S.get('excluded', {})
amb = ex.get('ambiguous', {})
rate = ex.get('rate_above_100', [])
tot = sum(amb.values())
add('quality', "مؤشرات محافظية استُبعدت لأن المصدر ينشر لها قيمتين مختلفتين",
    "Governorate indicators excluded because the source publishes two different values",
    [fig("عدد المؤشرات المستبعدة", "Excluded indicators", str(len(amb) + len(rate))),
     fig("عدد الحالات المتناقضة", "Conflicting cases", str(tot)),
     fig("أكبر حالة", "Largest case", (max(amb.items(), key=lambda x: x[1])[0] + ': ' + str(max(amb.values()))) if amb else '—'),
     fig("مؤشرات معدل تجاوزت 100", "Rate indicators above 100", str(len(rate)))],
    f"الاستبعاد يطبق عندما يعيد المصدر قيمتين مختلفتين لنفس (المؤشر، المحافظة، السنة) بلا تمييز بينهما؛ عدد الحالات = {tot}. ويُستبعد أي مؤشر «معدل» تتجاوز قيمته 100 لأن النسبة لا تتجاوز المئة.",
    f"An indicator is excluded when the source returns two different values for the same (indicator, governorate, year) with no label distinguishing them; there are {tot} such cases. Any 'rate' indicator whose value exceeds 100 is also excluded, because a percentage cannot.",
    "الاستبعاد أفضل من اختيار أحد الرقمين عشوائيًا أو حساب المتوسط بينهما، فكلاهما يخترع قيمة لم ينشرها المركز.",
    "Excluding is better than picking one of the two numbers at random or averaging them, since both invent a value IDSC did not publish.",
    f"استُبعد {len(amb) + len(rate)} مؤشرًا من أصل {len(amb) + len(rate) + 81}؛ وبذلك تُحسب كل تحليلات المحافظات على بيانات لا تحتمل قيمتين متعارضتين لنفس الخلية.",
    f"{len(amb) + len(rate)} indicators were excluded out of {len(amb) + len(rate) + 81}, so every governorate analysis runs on data that cannot carry two conflicting values for the same cell.",
    "IDSC — جداول مؤشرات المحافظات (فحص الاتساق)", "IDSC — governorate indicator tables (consistency check)")

# renumber
for i, a in enumerate(A, 1):
    a['id'] = i
json.dump(A, open('.', 'w'), ensure_ascii=False, indent=1)
secs = collections.Counter(a['section'] for a in A)
print("total", len(A), dict(secs))
