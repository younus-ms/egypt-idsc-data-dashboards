import subprocess, os, re

APP = '.'
OUT = '.'
os.makedirs(OUT, exist_ok=True)
html = open(APP, encoding='utf-8').read()

shots = [
    ('01_overview_ar', "SCREEN='overview';", 'ar', 1400, 1200),
    ('02_series_ar', "SEL_NAT=353; SEL_PER='monthly'; SCREEN='series';", 'ar', 1400, 1250),
    ('03_compare_gov_ar', "CMP_MODE='gov'; CMP_IND='عدد الأندية الرياضية'; CMP_YEAR=2019; SCREEN='compare';", 'ar', 1400, 1300),
    ('04_compare_intl_en', "CMP_MODE='intl'; CMP_INTL='GlobalCompetitivenessIndex'; SCREEN='compare';", 'en', 1400, 1000),
    ('05_simulation_ar', "SCREEN='sim';", 'ar', 1400, 1300),
    ('06_analyses_ar', "SCREEN='an';", 'ar', 1400, 1400),
    ('07_sources_ar', "SCREEN='src';", 'ar', 1400, 1400),
    ('08_overview_en', "SCREEN='overview';", 'en', 1400, 1200),
]

for name, boot, lang, w, h in shots:
    inject = f"""<script>
localStorage.setItem('idsc.lang','{lang}'); LANG='{lang}'; document.documentElement.lang='{lang}'; document.documentElement.dir=('{lang}'==='ar'?'rtl':'ltr');
document.addEventListener('DOMContentLoaded', function(){{ setTimeout(function(){{ {boot} render(); }}, 60); }});
</script>"""
    page = html.replace('</body>', inject + '\n</body>')
    path = f'.{name}.html'
    open(path, 'w', encoding='utf-8').write(page)
    png = f'{OUT}/{name}.png'
    cmd = ['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
           f'--window-size={w},{h}', '--hide-scrollbars', '--virtual-time-budget=8000',
           f'--screenshot={png}', f'file://{path}']
    subprocess.run(cmd, capture_output=True, text=True, timeout=100)
    ok = os.path.exists(png) and os.path.getsize(png) > 20000
    print(name, os.path.getsize(png) if os.path.exists(png) else 'MISSING', 'ok' if ok else 'SMALL')
    if os.path.exists(path):
        os.remove(path)
