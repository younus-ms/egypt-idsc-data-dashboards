import json, collections, os

# 1) prepare_gov writes the exclusion manifest
p = '.'
s = open(p, encoding='utf-8').read()
if 'excluded.json' not in s:
    s = s.replace(
"""print("rows", len(rows_out))""",
"""_amb_counts = collections.Counter()
for (i, g, y), vs in _seen.items():
    if len(vs) > 1:
        _amb_counts[i] += 1
json.dump({"ambiguous": dict(_amb_counts), "rate_above_100": sorted(RATE_TOO_HIGH)},
          open(os.path.join(D, 'excluded.json'), 'w'), ensure_ascii=False, indent=1)

print("rows", len(rows_out))""")
    open(p, 'w', encoding='utf-8').write(s)
    print('prepare_gov writes excluded.json')

# 2) snapshot carries it
p = '.'
s = open(p, encoding='utf-8').read()
if '"excluded"' not in s:
    s = s.replace(
"""snap = {""",
"""try:
    excluded = json.load(open(os.path.join(D, "excluded.json")))
except Exception:
    excluded = {"ambiguous": {}, "rate_above_100": []}

snap = {""")
    s = s.replace(
"""    "intl": {"indicators": inds, "meta": cat, "rows": rows},""",
"""    "intl": {"indicators": inds, "meta": cat, "rows": rows},
    "excluded": excluded,""")
    open(p, 'w', encoding='utf-8').write(s)
    print('snapshot carries excluded')

# 3) build_app passes it through
p = '.'
s = open(p, encoding='utf-8').read()
if '"excluded": snap.get' not in s:
    s = s.replace(
"""  "licence": {"ar": terms},""",
"""  "licence": {"ar": terms},
  "excluded": snap.get("excluded", {}),""")
    open(p, 'w', encoding='utf-8').write(s)
    print('build_app passes excluded')

# 4) analyses5 adds the exclusion analysis
p = '.'
s = open(p, encoding='utf-8').read()
if 'المؤشرات المستبعدة' not in s:
    s = s.replace(
"""# renumber""",
"""# excluded indicators analysis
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

# renumber""")
    open(p, 'w', encoding='utf-8').write(s)
    print('analyses5 adds exclusion analysis')
