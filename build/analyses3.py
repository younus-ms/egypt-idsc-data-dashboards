# -*- coding: utf-8 -*-
import json, statistics, collections, math
S = json.load(open('.'))
A = json.load(open('.'))
GOV = S['gov']; GOVPOP = S['govpop']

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
def gn(g):
    return GOV_EN.get(g, g)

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

# index by (indicator, year) -> {gov: value}
idx = collections.defaultdict(dict)
meta = {}
for r in GOV:
    idx[(r['i'], r['y'])][r['g']] = r['v']
    meta[r['i']] = (r['ien'], r['sen'], r['sar'], r['s'])

def years_of(ind):
    return sorted({y for (i, y) in idx if i == ind})

def gini(vals):
    v = sorted(vals)
    n = len(v)
    if n == 0 or sum(v) == 0: return None
    cum = sum((i + 1) * x for i, x in enumerate(v))
    return (2 * cum) / (n * sum(v)) - (n + 1) / n

def hhi(vals):
    tot = sum(vals)
    if not tot: return None
    return sum((x / tot) ** 2 for x in vals) * 10000

FACILITY = [
 ('عدد الأندية الرياضية', 'youth'), ('عدد المكتبات', 'culture'), ('عدد المخابز', 'supply'),
 ('عدد أقسام الشرطة', 'security'), ('عدد دور الحضانة', 'social'), ('عدد الأندية الرياضية', 'youth'),
 ('عدد محطات الرصد البيئى للهواء', 'environment'), ('عدد مصانع الأعلاف', 'agriculture'),
 ('عدد المحاكم', 'security'), ('عدد قصور الثقافة', 'culture'),
]

for ind, sec in FACILITY:
    ys = years_of(ind)
    if not ys: continue
    y = ys[-1]
    d = idx[(ind, y)]
    if len(d) < 10: continue
    vals = list(d.values()); tot = sum(vals)
    top = sorted(d.items(), key=lambda x: -x[1])[:3]
    share = sum(v for _, v in top) / tot * 100
    h = hhi(vals)
    low = min(d.items(), key=lambda x: x[1])
    ien, sen, sar, sk = meta[ind]
    add('gov', f"{ien}: التركز بين المحافظات", f"{ien}: concentration across governorates",
        [fig("الإجمالي", "National total", f"{fmt(tot)} ({y})"),
         fig("حصة أعلى 3 محافظات", "Top-3 governorate share", f"{fmt(share)}%"),
         fig("مؤشر هيرشمان-هيرفندال", "HHI", f"{fmt(h)}"),
         fig("أعلى محافظة", "Highest governorate", f"{gn(top[0][0])}: {fmt(top[0][1])}"),
         fig("أدنى محافظة", "Lowest governorate", f"{gn(low[0])}: {fmt(low[1])}")],
        f"حصة أعلى 3 = (مجموع الثلاثة ÷ الإجمالي) × 100 = ({' + '.join(fmt(v) for _, v in top)} ÷ {fmt(tot)}) × 100 = {fmt(share)}%؛ وHHI = Σ(حصة كل محافظة × 100)² = {fmt(h)}",
        f"Top-3 share = (sum of the three ÷ total) × 100 = ({' + '.join(fmt(v) for _, v in top)} ÷ {fmt(tot)}) × 100 = {fmt(share)}%; HHI = Σ(each governorate's share × 100)² = {fmt(h)}",
        f"البيانات لمؤشر «{ien}» في سنة {y} كما نشرها المركز لكل محافظة، دون تجميع لمحافظات.",
        f"Data for '{ien}' in {y} as IDSC published it per governorate, with no governorates merged.",
        f"أعلى ثلاث محافظات تستحوذ على {fmt(share)}% من إجمالي «{ien}» في {y}، و{'تركز عالٍ' if h > 2500 else ('تركز متوسط' if h > 1500 else 'توزيع متوازن نسبيًا')}؛ وأدنى محافظة هي {gn(low[0])} بـ {fmt(low[1])}.",
        f"The top three governorates hold {fmt(share)}% of the national total for '{ien}' in {y}, a {'highly concentrated' if h > 2500 else ('moderately concentrated' if h > 1500 else 'fairly balanced')} distribution; the lowest is {gn(low[0])} with {fmt(low[1])}.",
        f"IDSC — {ien} ({sar})، {y}", f"IDSC — {ien} ({sen}), {y}")

# per-capita analyses
PERCAP = [('عدد الأندية الرياضية', 'youth centres'), ('عدد المكتبات', 'libraries'),
          ('عدد المخابز', 'bakeries'), ('عدد دور الحضانة', 'nurseries')]
pyear = max(int(y) for g in GOVPOP for y in GOVPOP[g])
for ind, lab in PERCAP:
    ys = [y for y in years_of(ind) if str(y) in list(GOVPOP[list(GOVPOP)[0]].keys())]
    if not ys: continue
    y = ys[-1]
    d = idx[(ind, y)]
    rates = {}
    for g, v in d.items():
        p = GOVPOP.get(g, {}).get(str(y))
        if p: rates[g] = v / p * 100000
    if len(rates) < 10: continue
    top = max(rates.items(), key=lambda x: x[1]); low = min(rates.items(), key=lambda x: x[1])
    med = statistics.median(rates.values())
    ien, sen, sar, sk = meta[ind]
    add('gov', f"{ien} لكل 100 ألف نسمة", f"{ien} per 100,000 people",
        [fig("المتوسط الوطني", "National average", f"{fmt(sum(d.values()) / sum(GOVPOP[g][str(y)] for g in d if str(y) in GOVPOP.get(g, {})) * 100000)} لكل 100 ألف"),
         fig("أعلى محافظة", "Highest", f"{gn(top[0])}: {fmt(top[1])}"),
         fig("أدنى محافظة", "Lowest", f"{gn(low[0])}: {fmt(low[1])}"),
         fig("الوسيط", "Median", f"{fmt(med)}"),
         fig("نسبة الأعلى إلى الأدنى", "High-to-low ratio", f"{fmt(top[1] / low[1])} مرة")],
        f"المعدل لكل محافظة = (عدد «{ien}» ÷ السكان) × 100,000 = مثال {gn(top[0])}: ({fmt(d[top[0]])} ÷ {fmt(GOVPOP[top[0]][str(y)])}) × 100,000 = {fmt(top[1])}",
        f"Rate per governorate = (count of '{ien}' ÷ population) × 100,000, e.g. {gn(top[0])}: ({fmt(d[top[0]])} ÷ {fmt(GOVPOP[top[0]][str(y)])}) × 100,000 = {fmt(top[1])}",
        f"السكان من جدول مؤشرات المحافظات لسنة {y}؛ والمعدل يفترض أن الخدمة تُستخدم من سكان المحافظة نفسها.",
        f"Population comes from the governorate indicators table for {y}; the rate assumes the service serves the governorate's own residents.",
        f"بعد قسمة العدد على السكان يظهر أن {gn(top[0])} تتفوق على {gn(low[0])} بنحو {fmt(top[1] / low[1])} مرة في نصيب الفرد من «{ien}»، أي أن العدد الخام يخفي فارقًا أكبر في الإتاحة.",
        f"Once divided by population, {gn(top[0])} has about {fmt(top[1] / low[1])}x the per-person provision of {gn(low[0])} for '{ien}', so the raw counts hide a larger gap in access.",
        f"IDSC — {ien}، سكان المحافظات، {y}", f"IDSC — {ien}, governorate population, {y}")

# population Gini and primacy
pop_y = str(pyear)
pops = {g: GOVPOP[g][pop_y] for g in GOVPOP if pop_y in GOVPOP[g]}
if pops:
    tot = sum(pops.values())
    cairo = GOVPOP.get('محافظة القاهرة', {}).get(pop_y, 0)
    top2 = sorted(pops.values(), reverse=True)[:2]
    add('pop', "تركّز السكان بين المحافظات", "How concentrated the population is across governorates",
        [fig("إجمالي السكان", "Total population", f"{fmt(tot)} ({pop_y})"),
         fig("حصة القاهرة", "Cairo share", f"{fmt(cairo / tot * 100)}%"),
         fig("حصة القاهرة والإسكندرية", "Cairo and Alexandria", f"{fmt(sum(top2) / tot * 100)}%"),
         fig("معامل جيني للسكان", "Gini across governorates", f"{fmt(gini(list(pops.values())), 3)}")],
        f"حصة القاهرة = (سكان القاهرة ÷ الإجمالي) × 100 = ({fmt(cairo)} ÷ {fmt(tot)}) × 100 = {fmt(cairo / tot * 100)}%؛ وجيني = (2 × Σ(ترتيب × قيمة)) ÷ (عدد × مجموع) − (عدد + 1) ÷ عدد = {fmt(gini(list(pops.values())), 3)}",
        f"Cairo share = (Cairo population ÷ total) × 100 = ({fmt(cairo)} ÷ {fmt(tot)}) × 100 = {fmt(cairo / tot * 100)}%; Gini = (2 × Σ(rank × value)) ÷ (n × sum) − (n + 1) ÷ n = {fmt(gini(list(pops.values())), 3)}",
        f"السكان لسنة {pop_y} من جدول مؤشرات المحافظات؛ ومعامل جيني هنا يقيس تفاوت أحجام المحافظات لا تفاوت الدخل.",
        f"Population for {pop_y} from the governorate indicators table; this Gini measures inequality in governorate size, not income.",
        f"القاهرة وحدها تضم {fmt(cairo / tot * 100)}% من السكان، والجيني {fmt(gini(list(pops.values())), 3)} يعني {'تفاوتًا كبيرًا في أحجام المحافظات' if gini(list(pops.values())) > 0.5 else 'تفاوتًا متوسطًا في أحجام المحافظات'}، وهو ما يفسر تركّز الخدمات في محافظات بعينها.",
        f"Cairo alone holds {fmt(cairo / tot * 100)}% of the population, and a Gini of {fmt(gini(list(pops.values())), 3)} means {'large differences in governorate size' if gini(list(pops.values())) > 0.5 else 'moderate differences in governorate size'}, which explains why services cluster in particular governorates.",
        f"IDSC — سكان المحافظات، {pop_y}", f"IDSC — governorate population, {pop_y}")

# literacy gender gap
li_f = 'معدل الامية-اناث'; li_m = 'معدل الامية-ذكور'
ys = [y for y in years_of(li_f) if y in years_of(li_m)]
if ys:
    y = ys[-1]
    df = idx[(li_f, y)]; dm = idx[(li_m, y)]
    common = [g for g in df if g in dm]
    gaps = {g: df[g] - dm[g] for g in common}
    worst = max(gaps.items(), key=lambda x: x[1])
    best = min(gaps.items(), key=lambda x: x[1])
    add('edu', "فجوة الأمية بين الإناث والذكور في المحافظات", "The female-male illiteracy gap across governorates",
        [fig("متوسط الفجوة", "Mean gap", f"{fmt(statistics.mean(gaps.values()))} نقطة"),
         fig("أكبر فجوة", "Largest gap", f"{gn(worst[0])}: {fmt(worst[1])} نقطة"),
         fig("أصغر فجوة", "Smallest gap", f"{gn(best[0])}: {fmt(best[1])} نقطة"),
         fig("عدد المحافظات بفجوة أكبر من 10 نقاط", "Governorates with a gap above 10 points", str(sum(1 for v in gaps.values() if v > 10)))],
        f"الفجوة = معدل أمية الإناث − معدل أمية الذكور، ومتوسطها = مجموع الفجوات ÷ عدد المحافظات = {fmt(sum(gaps.values()))} ÷ {len(gaps)} = {fmt(statistics.mean(gaps.values()))} نقطة",
        f"Gap = female illiteracy − male illiteracy; mean = sum of gaps ÷ number of governorates = {fmt(sum(gaps.values()))} ÷ {len(gaps)} = {fmt(statistics.mean(gaps.values()))} points",
        f"المعدلان لمؤشرَي الأمية (10 سنوات فأكثر) لنفس السنة {y}، ولكل محافظة على حدة.",
        f"Both rates are the 10+ illiteracy indicators for the same year {y}, per governorate.",
        f"الفجوة موجبة في كل المحافظات تقريبًا، وأكبرها في {gn(worst[0])} بـ {fmt(worst[1])} نقطة، ما يعني أن {'الأمية بين الإناث مشكلة بنيوية لا استثناء محلي' if statistics.mean(gaps.values()) > 5 else 'الفجوة محدودة في المتوسط'}.",
        f"The gap is positive in nearly every governorate, largest in {gn(worst[0])} at {fmt(worst[1])} points, so female illiteracy is {'a structural problem rather than a local exception' if statistics.mean(gaps.values()) > 5 else 'limited on average'}.",
        f"IDSC — معدل الأمية للإناث والذكور، {y}", f"IDSC — illiteracy rate for females and males, {y}")

# change over years for youth centres
ind = 'عدد الأندية الرياضية'
ys = years_of(ind)
if len(ys) >= 2:
    y0, y1 = ys[0], ys[-1]
    d0 = idx[(ind, y0)]; d1 = idx[(ind, y1)]
    common = [g for g in d0 if g in d1]
    tot0 = sum(d0.values()); tot1 = sum(d1.values())
    grow = (tot1 / tot0 - 1) * 100 if tot0 else None
    ch = sorted(((g, d1[g] - d0[g]) for g in common), key=lambda x: -x[1])
    add('gov', f"{meta[ind][0]}: ما تغير بين {y0} و{y1}", f"{meta[ind][0]}: what changed between {y0} and {y1}",
        [fig("الإجمالي في البداية", "Total at start", f"{fmt(tot0)} ({y0})"),
         fig("الإجمالي في النهاية", "Total at end", f"{fmt(tot1)} ({y1})"),
         fig("نسبة التغير", "Change", pct(grow)),
         fig("أكبر زيادة", "Largest increase", f"{gn(ch[0][0])}: {fmt(ch[0][1])}"),
         fig("أكبر تراجع", "Largest fall", f"{gn(ch[-1][0])}: {fmt(ch[-1][1])}")],
        f"نسبة التغير = ({fmt(tot1)} ÷ {fmt(tot0)} − 1) × 100 = {pct(grow)}؛ والتغير لكل محافظة = قيمة {y1} − قيمة {y0}",
        f"Change = ({fmt(tot1)} ÷ {fmt(tot0)} − 1) × 100 = {pct(grow)}; each governorate's change = {y1} value − {y0} value",
        "السنتان منشورتان للمؤشر نفسه وبنفس التعريف، ولا تُقحم سنوات وسيطة غير منشورة.",
        "Both years are published for the same indicator and definition; no unpublished intermediate year is inserted.",
        f"الشبكة {'توسعت' if grow and grow > 0 else 'تراجعت'} بنسبة {pct(grow)} بين {y0} و{y1}، وأكبر إضافة في {gn(ch[0][0])}، بينما {'لم تتراجع أي محافظة' if ch[-1][1] >= 0 else 'تراجعت ' + gn(ch[-1][0])}.",
        f"The network {'expanded' if grow and grow > 0 else 'contracted'} by {pct(grow)} between {y0} and {y1}, with the largest addition in {gn(ch[0][0])}, while {'no governorate lost centres' if ch[-1][1] >= 0 else gn(ch[-1][0]) + ' recorded the largest fall'}.",
        f"IDSC — {meta[ind][0]}، {y0} و{y1}", f"IDSC — {meta[ind][0]}, {y0} and {y1}")

# correlation: literacy vs youth centres per 100k
ind = 'عدد الأندية الرياضية'
ys = [y for y in years_of(ind) if y in years_of('معدل الامية-10 سنوات فأكثر')]
if ys:
    y = ys[-1]
    dy = idx[(ind, y)]; dl = idx[('معدل الامية-10 سنوات فأكثر', y)]
    pts = []
    for g in dy:
        p = GOVPOP.get(g, {}).get(str(y))
        if p and g in dl:
            pts.append((dy[g] / p * 100000, dl[g], g))
    if len(pts) > 8:
        xs = [p[0] for p in pts]; ys2 = [p[1] for p in pts]
        mx = statistics.mean(xs); my = statistics.mean(ys2)
        num = sum((a - mx) * (b - my) for a, b in zip(xs, ys2))
        den = math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys2))
        r = num / den if den else 0
        add('gov', "هل ترتبط إتاحة مراكز الشباب بمعدل الأمية؟", "Is youth-centre provision linked to illiteracy?",
            [fig("عدد المحافظات", "Governorates", str(len(pts))),
             fig("معامل الارتباط", "Correlation", f"{fmt(r, 2)}"),
             fig("متوسط المراكز لكل 100 ألف", "Mean centres per 100,000", f"{fmt(mx)}"),
             fig("متوسط الأمية", "Mean illiteracy", f"{fmt(my)}%")],
            f"الارتباط = Σ(س−م̄س)(ص−م̄ص) ÷ √(Σ(س−م̄س)² × Σ(ص−م̄ص)²) على {len(pts)} محافظة = {fmt(r, 2)}",
            f"Correlation = Σ(x−x̄)(y−ȳ) ÷ √(Σ(x−x̄)² × Σ(y−ȳ)²) over {len(pts)} governorates = {fmt(r, 2)}",
            "الارتباط وصف إحصائي لسنة واحدة ولا يثبت سببية؛ الإتاحة تُقاس بالعدد لكل 100 ألف نسمة.",
            "The correlation describes a single year and proves no causation; provision is measured per 100,000 residents.",
            f"الارتباط {fmt(r, 2)} يشير إلى {'أن المحافظات الأقل أمية هي الأكثر إتاحة لمراكز الشباب' if r < -0.3 else ('علاقة ضعيفة بين الأمية وإتاحة مراكز الشباب' if abs(r) <= 0.3 else 'علاقة عكسية غير متوقعة')}.",
            f"A correlation of {fmt(r, 2)} suggests {'less literate governorates have more youth centres per person' if r < -0.3 else ('a weak link between illiteracy and youth-centre provision' if abs(r) <= 0.3 else 'an unexpected inverse relationship')}.",
            f"IDSC — مراكز الشباب، معدل الأمية، سكان المحافظات، {y}", f"IDSC — youth centres, illiteracy, governorate population, {y}")

print("after gov:", len(A))
json.dump(A, open('.', 'w'), ensure_ascii=False, indent=1)
