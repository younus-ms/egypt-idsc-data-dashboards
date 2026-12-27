import re, subprocess, os, sys, json

APP = '.'
html = open(APP, encoding='utf-8').read()

TEST = r"""
<script>
(function(){
  const R = {errors:[], checks:0, fails:[]};
  window.onerror = function(m, s, l, c, e){ R.errors.push('onerror: '+m+' @'+l+':'+c); };
  window.addEventListener('unhandledrejection', e=>R.errors.push('rejection: '+(e.reason&&e.reason.message||e.reason)));
  const origErr = console.error; console.error = function(){ R.errors.push('console.error: '+Array.from(arguments).join(' ')); origErr.apply(console, arguments); };
  function ok(cond, msg){ R.checks++; if(!cond) R.fails.push(msg); }
  function visibleText(){ return document.getElementById('app').innerText || ''; }
  function scanText(tag){
    const t = visibleText();
    if(/undefined|NaN|\[object Object\]/.test(t)) R.fails.push(tag+': bad token in text');
  }
  function run(){
    try{
      // overview
      SCREEN='overview'; render(); scanText('overview');
      ok(document.querySelectorAll('nav.tabs button').length===6, 'nav buttons != 6');
      ok(document.querySelectorAll('.kpi').length>=6, 'overview kpis < 6');
      // every national indicator, every periodicity
      let charts=0;
      for(const n of D.national){
        for(const p of Object.keys(n.series)){
          if(!n.series[p] || !n.series[p].length) continue;
          SEL_NAT=n.id; SEL_PER=p; SEL_RANGE=0; SCREEN='series'; render();
          const svg = document.querySelector('svg.chart');
          if(svg && svg.querySelectorAll('path').length) charts++;
        }
      }
      ok(charts>60, 'series charts rendered: '+charts);
      scanText('series');
      // comparison: every governorate indicator and year
      let cmps=0;
      const inds=[...new Set(GOV.map(r=>r.i))];
      for(const i of inds){
        const ys=[...new Set(GOV.filter(r=>r.i===i).map(r=>r.y))].sort();
        for(const y of ys){ CMP_MODE='gov'; CMP_IND=i; CMP_YEAR=y; CMP_PC=false; SCREEN='compare'; render(); cmps++; }
      }
      for(const pc of [true,false]){ CMP_MODE='gov'; CMP_PC=pc; render(); }
      let intls=0;
      for(const i of D.intl.indicators){ CMP_MODE='intl'; CMP_INTL=i; SCREEN='compare'; render(); intls++; }
      ok(cmps>200, 'gov comparisons: '+cmps);
      ok(intls>90, 'intl comparisons: '+intls);
      scanText('compare');
      // simulations
      SCREEN='sim'; render();
      const sims=['simPop','simUn','simRes','simDebt','simCls','simGap'];
      for(const s of sims){
        window[s]();
        const id = s.replace('sim','').toLowerCase();
        const box = document.getElementById('out-'+id);
        ok(!!box && /\d/.test(box.innerText), 'sim '+s+' produced no numeric output');
      }
      // change a few inputs
      const setv=(id,v)=>{const e=document.getElementById(id); if(e){e.value=v; e.dispatchEvent(new Event('input'));}};
      setv('s1-pop', 120000); setv('s1-year', 2035); simPop();
      setv('s2-target', 5); simUn();
      setv('s3-target', 8); simRes();
      setv('s4-target', 60); simDebt();
      setv('s5-target', 35); simCls();
      scanText('sim');
      // analyses: every section filter, both languages
      SCREEN='an'; AN_SEC='all'; AN_Q=''; render();
      const total = document.querySelectorAll('.analysis').length;
      ok(total===D.analyses.length, 'analyses rendered '+total+' of '+D.analyses.length);
      const secs=[...new Set(D.analyses.map(a=>a.section))];
      for(const s of secs){ AN_SEC=s; render(); ok(document.querySelectorAll('.analysis').length>0, 'empty section '+s); }
      AN_SEC='all'; render();
      // language switch both ways
      for(const l of ['en','ar','en','ar']){
        setLang(l);
        ok(document.documentElement.dir === (l==='ar'?'rtl':'ltr'), 'dir wrong for '+l);
        ok(document.documentElement.lang === l, 'lang attr wrong for '+l);
        scanText('lang '+l);
        SCREEN='overview'; render(); scanText('overview '+l);
        SCREEN='an'; render(); scanText('analyses '+l);
        SCREEN='src'; render(); scanText('sources '+l);
        SCREEN='sim'; render();
        for(const s of sims){ window[s](); }
      }
      // analyses content integrity
      for(const a of D.analyses){
        ok(a.figs && a.figs.length>0, 'analysis '+a.id+' has no figures');
        ok(a.f.ar && a.f.en, 'analysis '+a.id+' formula missing');
        ok(a.a.ar && a.a.en, 'analysis '+a.id+' assumption missing');
        ok(a.c.ar && a.c.en, 'analysis '+a.id+' conclusion missing');
        ok(a.t.ar && a.t.en, 'analysis '+a.id+' title missing');
      }
      // sources screen
      SCREEN='src'; render();
      ok(/terms-of-use/.test(document.body.innerText), 'licence source link missing');
    }catch(e){
      R.errors.push('exception: '+e.message+' | '+(e.stack||'').split('\n')[1]);
    }
    const out = {checks:R.checks, fails:R.fails.slice(0,40), failCount:R.fails.length, errors:R.errors.slice(0,20), errCount:R.errors.length};
    const d = document.createElement('div'); d.id='SELFTEST'; d.textContent = 'SELFTEST::'+JSON.stringify(out);
    document.body.appendChild(d);
    document.title = 'ST:'+out.errCount+':'+out.failCount+':'+out.checks;
  }
  if(document.readyState==='complete') setTimeout(run, 300);
  else window.addEventListener('load', ()=>setTimeout(run, 300));
})();
</script>
"""

test_html = html.replace('</body>', TEST + '\n</body>')
open('.', 'w', encoding='utf-8').write(test_html)

cmd = ['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--disable-dev-shm-usage',
       '--virtual-time-budget=60000','--run-all-compositor-stages-before-draw','--dump-dom',
       'file://.']
p = subprocess.run(cmd, capture_output=True, text=True, timeout=110)
dom = p.stdout
m = re.search(r'SELFTEST::(\{.*?\})</div>', dom, re.S)
if not m:
    print('NO RESULT. stderr tail:')
    print(p.stderr[-2000:])
    t = re.search(r'<title>(.*?)</title>', dom)
    print('title:', t.group(1) if t else None)
    sys.exit(1)
res = json.loads(m.group(1))
print(json.dumps(res, ensure_ascii=False, indent=1))
