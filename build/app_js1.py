JS1 = r"""
/* ============ i18n ============ */
const I18N = {
  title:{ar:"لوحات مؤشرات مصر (IDSC)",en:"Egypt IDSC data dashboards"},
  subtitle:{ar:"مؤشرات اقتصادية واجتماعية من مركز المعلومات ودعم اتخاذ القرار — تعمل بلا إنترنت",en:"Economic and social indicators from Egypt's Information and Decision Support Center — runs fully offline"},
  nav_overview:{ar:"نظرة عامة",en:"Overview"},
  nav_series:{ar:"السلاسل الزمنية",en:"Series"},
  nav_compare:{ar:"المقارنة",en:"Comparison"},
  nav_sim:{ar:"المحاكاة",en:"Simulation"},
  nav_an:{ar:"التحليلات المرقمة",en:"Numbered analyses"},
  nav_src:{ar:"المصادر والمنهج",en:"Sources and method"},
  lang:{ar:"اللغة",en:"Language"},
  default_lang:{ar:"اللغة الافتراضية",en:"Default language"},
  arabic:{ar:"العربية",en:"Arabic"},
  english:{ar:"الإنجليزية",en:"English"},
  expl:{ar:"شرح مبسط",en:"Plain explanation"},
  what_measures:{ar:"ما الذي يقيسه؟",en:"What it measures"},
  analogy:{ar:"تشبيه من الحياة اليومية",en:"An everyday analogy"},
  where_from:{ar:"من أين تأتي الأرقام؟",en:"Where the numbers come from"},
  why_matters:{ar:"لماذا يهم؟",en:"Why it matters"},
  latest:{ar:"أحدث قيمة",en:"Latest value"},
  change:{ar:"التغير",en:"Change"},
  unit:{ar:"الوحدة",en:"Unit"},
  source:{ar:"المصدر",en:"Source"},
  year:{ar:"السنة",en:"Year"},
  value:{ar:"القيمة",en:"Value"},
  indicator:{ar:"المؤشر",en:"Indicator"},
  period:{ar:"الدورية",en:"Frequency"},
  governorate:{ar:"المحافظة",en:"Governorate"},
  country:{ar:"الدولة",en:"Country"},
  rank:{ar:"الترتيب",en:"Rank"},
  of:{ar:"من",en:"of"},
  analysis:{ar:"تحليل",en:"analysis"},
  analyses:{ar:"تحليلًا مرقّمًا",en:"numbered analyses"},
  figures:{ar:"الأرقام المحسوبة",en:"Computed figures"},
  formula:{ar:"المعادلة بالأرقام",en:"Formula with the numbers"},
  assumption:{ar:"الافتراض",en:"Assumption"},
  conclusion:{ar:"الخلاصة",en:"Conclusion"},
  all_sections:{ar:"كل الأقسام",en:"All sections"},
  search:{ar:"بحث",en:"Search"},
  sim_inputs:{ar:"المدخلات",en:"Inputs"},
  sim_out:{ar:"النتيجة",en:"Result"},
  measured:{ar:"مقيس",en:"Measured"},
  projected:{ar:"متوقع",en:"Projected"},
  reverse:{ar:"الحساب العكسي",en:"Reverse calculation"},
  no_data:{ar:"لا توجد بيانات",en:"No data"},
  loading:{ar:"جارٍ التحميل…",en:"Loading…"},
  top10:{ar:"أعلى 10",en:"Top 10"},
  bottom10:{ar:"أدنى 10",en:"Bottom 10"},
  per_capita:{ar:"لكل 100 ألف نسمة",en:"Per 100,000 people"},
  raw:{ar:"العدد الخام",en:"Raw count"},
  mode:{ar:"طريقة العرض",en:"View"},
  gov_mode:{ar:"محافظات مصر",en:"Egypt's governorates"},
  intl_mode:{ar:"مقارنة دولية",en:"International"},
  points:{ar:"نقطة",en:"points"},
  years:{ar:"سنة",en:"years"},
  data_note:{ar:"كل قيمة في هذا التطبيق مأخوذة كما نشرها المركز، وكل رقم محسوب يظهر بمعادلته.",en:"Every value in this app is shown as IDSC published it, and every computed figure shows its formula."},
  coverage:{ar:"التغطية",en:"Coverage"},
  indicators:{ar:"مؤشر",en:"indicators"},
  govs:{ar:"محافظة",en:"governorates"},
  retrieved:{ar:"تاريخ السحب",en:"Retrieved"},
  licence:{ar:"الترخيص وشروط الاستخدام",en:"Licence and terms of use"},
  gaps:{ar:"فجوات وحدود البيانات",en:"Data gaps and limits"},
  errors_found:{ar:"أخطاء بيانات رصدت وعولجت",en:"Data errors found and handled"},
  method:{ar:"المنهج",en:"Method"},
  access:{ar:"مسار الوصول للبيانات",en:"How the data was obtained"},
  apply:{ar:"احسب",en:"Compute"},
  target:{ar:"الهدف",en:"Target"},
  needed:{ar:"المطلوب",en:"Required"},
  now:{ar:"الآن",en:"Now"},
  in_year:{ar:"في سنة",en:"in"},
  add_analysis:{ar:"التحليلات",en:"Analyses"},
};

let LANG = localStorage.getItem('idsc.lang') || 'ar';
function t(k){ const o = I18N[k]; return o ? (o[LANG] || o.en || k) : k; }
function T(obj){ if(!obj) return ''; return obj[LANG] || obj.en || obj.ar || ''; }

/* ============ helpers ============ */
function fmtN(x, d){
  if(x===null||x===undefined||isNaN(x)) return '—';
  d = (d===undefined)? (Math.abs(x)>=100?0:2) : d;
  if(Math.abs(x)>=1000) d = 0;
  return Number(x).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
}
function fmtPct(x,d){ if(x===null||x===undefined||isNaN(x)) return '—'; return '<span class="ltr">' + (x>0?'+':'') + fmtN(x, d===undefined?1:d) + '%</span>'; }
function esc(s){ return String(s).replace(/[&<>"]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
function expl(id, parts){
  // parts: {what:[ar,en], analogy:[ar,en], source:[ar,en], why:[ar,en]}
  const row = (label, pair) => pair ? `<p><b>${label}:</b> ${esc(pair[LANG==='ar'?0:1])}</p>` : '';
  return `<details class="expl" id="${id}"><summary>${t('expl')} / Plain explanation</summary><div class="body">
    ${row(t('what_measures'), parts.what)}
    ${row(t('analogy'), parts.analogy)}
    ${row(t('where_from'), parts.source)}
    ${row(t('why_matters'), parts.why)}
  </div></details>`;
}
function el(html){ const d=document.createElement('div'); d.innerHTML=html.trim(); return d.firstElementChild; }

/* ============ charts (hand-written SVG) ============ */
const COLORS = ['#0f6b5c','#b4552d','#b8860b','#2b6cb0','#7b4b94','#4a7c59','#a83232'];
function svgLine(series, opts){
  opts = opts||{};
  const w = opts.w||720, h = opts.h||300, padL=58, padR=30, padT=14, padB=34;
  const all = series.flatMap(s=>s.points);
  if(!all.length) return `<div class="sub">${t('no_data')}</div>`;
  let xs = all.map(p=>p[0]), ys = all.map(p=>p[1]);
  let x0=Math.min(...xs), x1=Math.max(...xs);
  let y0=Math.min(...ys), y1=Math.max(...ys);
  if(y0>0 && y0/(y1||1) < 0.35) y0 = 0;
  if(y0===y1){ y0-=1; y1+=1; }
  const pad=(y1-y0)*0.08; y1+=pad; if(y0<0) y0-=pad;
  const X = v => padL + (x1===x0?0:(v-x0)/(x1-x0))*(w-padL-padR);
  const Y = v => h-padB - (v-y0)/(y1-y0)*(h-padT-padB);
  let g='';
  for(let i=0;i<=4;i++){
    const yy = y0 + (y1-y0)*i/4;
    g += `<line class="gridline" x1="${padL}" x2="${w-padR}" y1="${Y(yy)}" y2="${Y(yy)}"/>
          <text class="axis" x="${padL-6}" y="${Y(yy)+3}" text-anchor="end">${fmtN(yy,0)}</text>`;
  }
  const ticks = 5;
  for(let i=0;i<=ticks;i++){
    const xv = x0 + (x1-x0)*i/ticks;
    g += `<text class="axis" x="${X(xv)}" y="${h-12}" text-anchor="middle">${opts.xFmt?opts.xFmt(xv):Math.round(xv)}</text>`;
  }
  let paths='';
  series.forEach((s,i)=>{
    const col = s.color||COLORS[i%COLORS.length];
    if(opts.dash) {} 
    let dpath = s.points.map((p,j)=>`${j?'L':'M'}${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join(' ');
    paths += `<path d="${dpath}" fill="none" stroke="${col}" stroke-width="2.2" ${s.dash?'stroke-dasharray="6 4"':''} stroke-linejoin="round"/>`;
    if(opts.dots) s.points.forEach(p=>{ paths += `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="2.6" fill="${col}"/>`; });
  });
  return `<svg class="chart" viewBox="0 0 ${w} ${h}" role="img">${g}${paths}</svg>`;
}
function svgBars(items, opts){
  opts = opts||{};
  const w = opts.w||720, rowH = 22, padL = opts.padL||150, padR=60, padT=6;
  const h = padT + items.length*rowH + 10;
  const max = Math.max(...items.map(i=>i.value), 1);
  let out = '';
  items.forEach((it,i)=>{
    const y = padT + i*rowH;
    const bw = Math.max(1,(it.value/max)*(w-padL-padR));
    out += `<text class="axis" x="${padL-8}" y="${y+14}" text-anchor="end">${esc(it.label)}</text>
      <rect x="${padL}" y="${y+3}" width="${bw}" height="${rowH-8}" rx="3" fill="${it.color||'#0f6b5c'}"/>
      <text class="axis" x="${padL+bw+6}" y="${y+14}">${esc(it.display!==undefined?it.display:fmtN(it.value))}</text>`;
  });
  return `<svg class="chart" viewBox="0 0 ${w} ${h}" role="img">${out}</svg>`;
}

/* ============ data access ============ */
const D = DATA;
const NAT = {}; D.national.forEach(n=>NAT[n.id]=n);
const NATLIST = D.national.slice().sort((a,b)=>a.en.localeCompare(b.en));
const GOV = D.gov;
const GOVPOP = D.govpop;
const GOV_EN = D.gov_en || {};
function govName(g){ return LANG==='ar' ? g : (GOV_EN[g]||g); }

function natSeries(n, key){
  const rows = (n.series[key]||[]).filter(r=>r.v!==null && r.v!==undefined);
  return rows;
}
function periodsOf(n){ return Object.keys(n.series).filter(k=>n.series[k] && n.series[k].length); }
const PER_LABEL = {annual:{ar:'سنوي',en:'Annual'},fiscal:{ar:'سنوي مالي',en:'Fiscal year'},
  monthly:{ar:'شهري',en:'Monthly'},quarterly:{ar:'ربع سنوي',en:'Quarterly'},
  quarterly2:{ar:'ربع سنوي',en:'Quarterly'},school_year:{ar:'سنة دراسية',en:'School year'}};
function perLabel(k){ const o=PER_LABEL[k]; return o?(o[LANG]||o.en):k; }

/* ============ shell ============ */
let SCREEN = 'overview';
function setLang(l){
  LANG = l; localStorage.setItem('idsc.lang', l);
  document.documentElement.lang = l;
  document.documentElement.dir = (l==='ar') ? 'rtl' : 'ltr';
  render();
}
function nav(){
  const items = [['overview','nav_overview'],['series','nav_series'],['compare','nav_compare'],
                 ['sim','nav_sim'],['an','nav_an'],['src','nav_src']];
  return items.map(([k,label])=>`<button class="${SCREEN===k?'on':''}" data-nav="${k}">${t(label)}</button>`).join('');
}
function render(){
  document.getElementById('app').innerHTML = `
    <header class="top">
      <div class="topbar">
        <div class="brand"><b>${t('title')}</b><span>${t('subtitle')}</span></div>
        <div class="spacer"></div>
        <div class="ctrl"><span>${t('lang')}:</span>
          <button id="lang-ar" class="${LANG==='ar'?'on':''}">العربية</button>
          <button id="lang-en" class="${LANG==='en'?'on':''}">English</button>
        </div>
      </div>
      <nav class="tabs">${nav()}</nav>
    </header>
    <main id="main"></main>
    <div class="footer">${t('data_note')}<br>IDSC — ${D.meta.retrieved}</div>`;
  document.getElementById('lang-ar').onclick=()=>setLang('ar');
  document.getElementById('lang-en').onclick=()=>setLang('en');
  document.querySelectorAll('[data-nav]').forEach(b=>b.onclick=()=>{ SCREEN=b.dataset.nav; render(); window.scrollTo(0,0); });
  const main = document.getElementById('main');
  if(SCREEN==='overview') main.innerHTML = viewOverview();
  else if(SCREEN==='series') main.innerHTML = viewSeries();
  else if(SCREEN==='compare') main.innerHTML = viewCompare();
  else if(SCREEN==='sim') main.innerHTML = viewSim();
  else if(SCREEN==='an') main.innerHTML = viewAnalyses();
  else main.innerHTML = viewSources();
  wire();
}

/* ============ overview ============ */
function kpi(nid, key, d, labelAr, labelEn, extra){
  const n = NAT[nid]; if(!n) return '';
  const s = natSeries(n, key); if(!s.length) return '';
  const last = s[s.length-1], prev = s.length>1?s[s.length-2]:null;
  const ch = prev && prev.v ? (last.v/prev.v-1)*100 : null;
  return `<div class="kpi"><div class="l">${esc(LANG==='ar'?labelAr:labelEn)}</div>
    <div class="v">${fmtN(last.v,d)} <span class="sub" style="font-size:12px">${esc(LANG==='ar'?(last.ua||last.u||''):(last.u||''))}</span></div>
    <div class="d">${esc(last.lab||last.d)} ${ch!==null?`<span style="color:${ch>=0?'#1f7a4d':'#a83232'}">${fmtPct(ch)}</span>`:''}</div>
    <div class="d">${esc(extra||'')}</div></div>`;
}
function viewOverview(){
  const pop = natSeries(NAT[353],'monthly');
  const gr = natSeries(NAT[1359],'fiscal');
  const un = natSeries(NAT[505],'annual');
  const res = natSeries(NAT[899],'monthly');
  const cards = [
    kpi(353,'monthly',1,'عدد السكان','Population','IDSC — السكان'),
    kpi(505,'annual',1,'معدل البطالة','Unemployment rate','IDSC — قوة العمل'),
    kpi(1359,'fiscal',1,'نمو الناتج الحقيقي','Real GDP growth','IDSC — الحسابات القومية'),
    kpi(899,'monthly',1,'الاحتياطي الأجنبي','Net reserves','IDSC — البنك المركزي'),
    kpi(1216,'fiscal',1,'الدين الخارجي/الناتج','External debt / GDP','IDSC — الدين الخارجي'),
    kpi(864,'fiscal',1,'الودائع بالبنوك','Bank deposits','IDSC — البنك المركزي'),
  ].join('');
  const popPts = pop.slice(-120).map(r=>[Date.parse(r.d), r.v]);
  const grPts = gr.slice(-20).map(r=>[r.d.slice(0,4), r.v]);
  const resPts = res.slice(-120).map(r=>[Date.parse(r.d), r.v]);
  const nAnalyses = D.analyses.length;
  const nGov = Object.keys(GOVPOP).length;
  return `
  <div class="card">
    <h1>${t('title')}</h1>
    <p class="sub">${t('subtitle')}</p>
    <div class="grid g6" style="margin-top:12px">${cards}</div>
    ${expl('ov-kpi',{
      what:['ستة مؤشرات وطنية مختارة تغطي السكان وسوق العمل والنمو والاحتياطي والدين والودائع، وكل بطاقة تعرض أحدث قيمة منشورة وتغيرها عن القيمة السابقة.',
            'Six national indicators covering population, the labour market, growth, reserves, debt and deposits; each card shows the latest published value and its change from the previous one.'],
      analogy:['مثل لوحة قيادة السيارة: ستة عدادات تكفي لمعرفة الاتجاه قبل النظر في تفاصيل المحرك.',
               'Like a car dashboard: six gauges are enough to know the direction before looking inside the engine.'],
      source:['القيم من قاعدة مؤشرات المركز (idsc.gov.eg/indicators) كما سُحبت في '+D.meta.retrieved+'.',
              'Values come from the IDSC indicator database (idsc.gov.eg/indicators) as retrieved on '+D.meta.retrieved+'.'],
      why:['تحدد البطاقات ما إذا كانت الصورة الكلية تتحسن أم تسوء قبل الدخول في تحليل تفصيلي.',
           'The cards show whether the big picture is improving or deteriorating before any detailed analysis.']
    })}
  </div>
  <div class="two">
    <div class="card">
      <h2>${LANG==='ar'?'عدد السكان شهريًا':'Population, monthly'}</h2>
      ${svgLine([{name:'pop',points:popPts}],{h:260,xFmt:v=>new Date(v).getFullYear()})}
      <div class="sub">${LANG==='ar'?'آخر '+popPts.length+' شهرًا منشورًا — الوحدة: ألف نسمة':'Last '+popPts.length+' published months — unit: thousand persons'}</div>
      ${expl('ov-pop',{
        what:['عدد السكان المقدر شهريًا على مستوى الجمهورية، بالآلاف.',
              'The monthly population estimate for the whole country, in thousands.'],
        analogy:['مثل عدّاد في مدخل مدينة يزيد كل دقيقة؛ الشكل يوضح سرعة الزيادة لا العدد وحده.',
                 'Like a counter at a city gate that ticks every minute; the shape shows the speed of increase, not just the total.'],
        source:['IDSC — عدد السكان، سلسلة شهرية من الجهاز المركزي للتعبئة العامة والإحصاء.',
                'IDSC — population, a monthly series sourced from the Central Agency for Public Mobilization and Statistics.'],
        why:['كل معدل نصيب فردي في هذا التطبيق يُقسم على هذا الرقم، فتغير السكان يغير كل المعدلات.',
             'Every per-person rate in this app divides by this number, so a change in population changes every rate.']
      })}
    </div>
    <div class="card">
      <h2>${LANG==='ar'?'نمو الناتج الحقيقي':'Real GDP growth'}</h2>
      ${svgLine([{name:'gr',points:grPts}],{h:260})}
      <div class="sub">${LANG==='ar'?'آخر '+grPts.length+' سنة مالية — النسبة المئوية':'Last '+grPts.length+' fiscal years — per cent'}</div>
      ${expl('ov-gr',{
        what:['معدل نمو الناتج المحلي الإجمالي بالأسعار الثابتة، أي نمو الحجم الحقيقي للإنتاج.',
              'Real GDP growth at constant prices, that is growth in the actual volume of output.'],
        analogy:['مثل مقارنة عدد الأطباق التي يخرجها مطبخ سنويًا، لا قيمة فاتورتها بعد ارتفاع الأسعار.',
                 'Like comparing how many dishes a kitchen serves each year, not the size of its bill after prices rise.'],
        source:['IDSC — معدل النمو الحقيقي، وزارة التخطيط والحسابات القومية.',
                'IDSC — real growth rate, Ministry of Planning and national accounts.'],
        why:['النمو الحقيقي هو ما يحدد إن كانت الوظائف الجديدة تكفي الداخلين إلى سوق العمل.',
             'Real growth decides whether new jobs can absorb those entering the labour market.']
      })}
    </div>
  </div>
  <div class="card">
    <h2>${LANG==='ar'?'ماذا يحتوي هذا التطبيق؟':'What this app contains'}</h2>
    <div class="grid g6">
      <div class="kpi"><div class="v">${nAnalyses}</div><div class="l">${t('analyses')}</div></div>
      <div class="kpi"><div class="v">${D.national.length}</div><div class="l">${LANG==='ar'?'مؤشرًا وطنيًا':'national indicators'}</div></div>
      <div class="kpi"><div class="v">${nGov}</div><div class="l">${t('govs')}</div></div>
      <div class="kpi"><div class="v">${new Set(GOV.map(r=>r.i)).size}</div><div class="l">${LANG==='ar'?'مؤشرًا للمحافظات':'governorate indicators'}</div></div>
      <div class="kpi"><div class="v">${D.intl.indicators.length}</div><div class="l">${LANG==='ar'?'مؤشرًا دوليًا':'international indicators'}</div></div>
      <div class="kpi"><div class="v">${D.intl.rows.length.toLocaleString('en-US')}</div><div class="l">${LANG==='ar'?'قيمة دولية':'international values'}</div></div>
    </div>
    ${expl('ov-counts',{
      what:['أعداد ما يحتويه التطبيق: تحليلات مرقمة، مؤشرات وطنية بسلاسلها الزمنية، مؤشرات محافظات، ومؤشرات دولية.',
            'Counts of what the app holds: numbered analyses, national indicators with their series, governorate indicators, and international indicators.'],
      analogy:['مثل فهرس مكتبة: يخبرك بما تحويه الرفوف قبل أن تبدأ القراءة.',
               'Like a library index: it tells you what the shelves hold before you start reading.'],
      source:['محسوبة من ملف البيانات المدمج في هذه الصفحة، لا من تقدير.',
              'Counted from the data file embedded in this page, not estimated.'],
      why:['تعرف فورًا إن كان المؤشر الذي تبحث عنه موجودًا في هذا الإصدار.',
           'You can see at once whether the indicator you need exists in this release.']
    })}
    <div class="note" style="margin-top:10px">${LANG==='ar'
      ? 'بيانات المحافظات في هذا الإصدار تغطي 2013–2022 وأغلبها أعداد منشآت، وبيانات المؤشرات الوطنية تغطي 1980–2026 حسب المؤشر. المؤشرات الدولية لقطة واحدة لكل مؤشر لا سلسلة زمنية.'
      : 'Governorate data in this release covers 2013–2022 and is mostly facility counts; national indicators cover 1980–2026 depending on the indicator. International indicators are a single observation per index, not a time series.'}</div>
  </div>`;
}
"""
