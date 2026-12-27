import json, os, sys
sys.path.insert(0, '.')
from app_css import CSS
from app_js1 import JS1
from app_js2 import JS2
from app_js3 import JS3
from app_js4 import JS4

B = '.'
snap = json.load(open(f'{B}/snapshot.json'))
analyses = json.load(open(f'{B}/analyses.json'))
terms = open(f'{B}/terms_ar.txt', encoding='utf-8').read()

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

AR_UNITS = [
    ('Thousand persons', 'ألف نسمة'), ('Million persons', 'مليون نسمة'),
    ('Billion Dollar', 'مليار دولار'), ('Million Dollar', 'مليون دولار'),
    ('Billion L.E', 'مليار جنيه'), ('Million L.E', 'مليون جنيه'),
    ('Thousand L.E', 'ألف جنيه'), ('Million Student', 'مليون تلميذ'),
    ('Thousand Class', 'ألف فصل'), ('Thousand School', 'ألف مدرسة'),
    ('Thousand Card', 'ألف بطاقة'), ('Thousand', 'ألف'), ('Million', 'مليون'),
    ('Billion', 'مليار'), (' persons', ' نسمة'), (' students', ' تلميذ'),
]
def ar_fig(v):
    out = v
    for a, b in AR_UNITS:
        out = out.replace(a, b)
    return out
for a in analyses:
    for f in a['figs']:
        f['va'] = ar_fig(f['v'])
    a['f']['ar'] = ar_fig(a['f']['ar'])
    a['c']['ar'] = ar_fig(a['c']['ar'])

data = {
  "meta": snap["meta"],
  "national": snap["national"],
  "gov": snap["gov"],
  "govpop": snap["govpop"],
  "intl": snap["intl"],
  "gov_en": GOV_EN,
  "analyses": analyses,
  "licence": {"ar": terms},
  "excluded": snap.get("excluded", {}),
}

html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>لوحات مؤشرات مصر (IDSC) — Egypt IDSC data dashboards</title>
<meta name="description" content="Offline bilingual app for Egypt's IDSC indicators: 50 national indicators, governorate indicators and international comparisons, with {len(analyses)} numbered analyses and six simulations.">
<style>{CSS}</style>
</head>
<body>
<div id="app"><div style="padding:40px;text-align:center;color:#5b6b7a">جارٍ التحميل… / Loading…</div></div>
<script>
const DATA = {json.dumps(data, ensure_ascii=False, separators=(',', ':'))};
{JS1}
{JS2}
{JS3}
{JS4}
</script>
</body>
</html>
"""

os.makedirs('.', exist_ok=True)
out = '.'
open(out, 'w', encoding='utf-8').write(html)
print('wrote', out, os.path.getsize(out), 'bytes; analyses', len(analyses))
