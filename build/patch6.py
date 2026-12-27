p = '.'
s = open(p, encoding='utf-8').read()
if 'AR_UNITS' not in s:
    s = s.replace("""data = {""",
"""AR_UNITS = [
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

data = {""")
    open(p, 'w', encoding='utf-8').write(s)
    print('build_app patched for arabic units')

# JS: use va in Arabic for figures
p2 = '.'
s2 = open(p2, encoding='utf-8').read()
s2 = s2.replace("""<div class="v num">${esc(f.v)}</div>""", """<div class="v num">${esc(LANG==='ar'?(f.va||f.v):f.v)}</div>""")
open(p2, 'w', encoding='utf-8').write(s2)
p3 = '.'
s3 = open(p3, encoding='utf-8').read()
s3 = s3.replace("""<div class="v num">${esc(f.v)}</div>""", """<div class="v num">${esc(LANG==='ar'?(f.va||f.v):f.v)}</div>""")
open(p3, 'w', encoding='utf-8').write(s3)
print('js patched')
