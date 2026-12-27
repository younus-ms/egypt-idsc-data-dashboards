JS4 = r"""
/* ============ sources and method ============ */
function viewSources(){
  const lic = D.licence || {};
  return `
  <div class="card">
    <h1>${t('nav_src')}</h1>
    <h2>${t('access')}</h2>
    <p>${LANG==='ar'
      ?'بيانات هذا التطبيق سُحبت من خوادم مركز المعلومات ودعم اتخاذ القرار مباشرة، بلا وسيط ولا نسخة طرف ثالث.'
      :'The data in this app was pulled directly from IDSC servers, with no intermediary and no third-party copy.'}</p>
    <table>
      <thead><tr><th>${LANG==='ar'?'المسار':'Path'}</th><th>${LANG==='ar'?'الاستخدام':'Use'}</th></tr></thead>
      <tbody>
        <tr><td class="formula">POST https://idsc.gov.eg/kms/api/IDSCIntegration/GetIndicatorsIDSC</td>
            <td>${LANG==='ar'?'فهرس المؤشرات (50 مؤشرًا)':'Indicator catalogue (50 indicators)'}</td></tr>
        <tr><td class="formula">POST https://idsc.gov.eg/kms/api/IDSCIntegration/GetDatasetValuesWithPaginationIDSC</td>
            <td>${LANG==='ar'?'قيم كل مؤشر بدورياته':'Values per indicator and frequency'}</td></tr>
        <tr><td class="formula">GET https://www.egis.idsc.gov.eg/server/rest/services/…/FeatureServer/0/query</td>
            <td>${LANG==='ar'?'جداول مؤشرات المحافظات والمؤشرات الدولية':'Governorate tables and international indicators'}</td></tr>
        <tr><td class="formula">https://idsc.gov.eg/dashboard</td>
            <td>${LANG==='ar'?'صفحة اللوحات المعلوماتية المرجعية':'The dashboards page this project maps'}</td></tr>
      </tbody>
    </table>
    <div class="note" style="margin-top:10px">${LANG==='ar'
      ?'المسار /api/ بدون /kms محجوب بجدار حماية المركز لكل العملاء ويعيد صفحة «Web Page Blocked»، بينما مسار /kms/api/ يعمل ويقدم نفس البيانات من نفس الخادم. سُحب كل شيء بتاريخ '
      :'The /api/ path without /kms is blocked by IDSC\'s firewall for every client and returns a "Web Page Blocked" page, while /kms/api/ answers with the same data from the same server. Everything was retrieved on '}
      <b>${D.meta.retrieved}</b>.</div>
  </div>
  <div class="card">
    <h2>${t('licence')}</h2>
    <p>${LANG==='ar'?'نص سياسة الاستخدام كما نشرها المركز (مقتبس حرفيًا):':'The usage policy as published by IDSC (quoted verbatim in Arabic):'}</p>
    <div class="formula" style="white-space:pre-wrap">${esc(lic.ar||'')}</div>
    <h3>${LANG==='ar'?'الخلاصة بالعربية':'Summary in Arabic'}</h3>
    <p>${LANG==='ar'
      ?'المحتوى متاح للاستخدام الشخصي غير التجاري فقط (عرض وتحميل وطباعة)، ويُحظر التعديل أو إعادة النشر أو التوزيع أو البيع أو إنشاء أعمال مشتقة دون إذن كتابي مسبق من المركز. كل حقوق الملكية الفكرية للمركز. المركز لا يضمن دقة المحتوى أو اكتماله.'
      :'The content is provided for informational and educational use only; you may view, download and print it for personal, non-commercial use. Modifying, reproducing, distributing, transmitting, publishing, licensing, creating derivative works from, or selling any content requires IDSC\'s prior written permission. All intellectual property belongs to IDSC, and IDSC gives no warranty of accuracy or completeness.'}</p>
    <div class="err">${LANG==='ar'
      ?'أثر ذلك على هذا المشروع: التطبيق أداة شخصية/تعليمية لعرض وتحليل بيانات المركز، ولا يجوز إعادة نشره أو توزيعه أو بيعه دون إذن كتابي من المركز، ولا استخدامه تجاريًا.'
      :'What this means for the project: the app is a personal and educational tool for viewing and analysing IDSC data. It must not be redistributed, republished or sold without IDSC\'s written permission, and it must not be used commercially.'}</div>
    <p class="src">${LANG==='ar'?'المصدر:':'Source:'} https://idsc.gov.eg/terms-of-use/11</p>
  </div>
  <div class="card">
    <h2>${t('gaps')}</h2>
    <ul>
      <li>${LANG==='ar'
        ?'قاعدة مؤشرات المركز تعيد الإجمالي الوطني فقط عند طلب القيم، رغم أن الفهرس يذكر أبعادًا للمحافظة والعمر والنوع؛ لذلك جاء التفصيل المحافظي من جداول GIS الرسمية وليس من نفس الـAPI.'
        :'The indicator API returns national totals only when values are requested, although the catalogue lists governorate, age and sex dimensions; governorate detail therefore comes from the official GIS tables, not from the same API.'}</li>
      <li>${LANG==='ar'
        ?'خدمة مؤشرات الصحة للمحافظات على خادم GIS تعيد صفر صفوف (الطبقة فارغة على الخادم) — فجوة حقيقية في المصدر، لم تُملأ بأي تقدير.'
        :'The health governorate service on the GIS server returns zero rows (the layer is empty server-side) — a genuine gap in the source, not filled by any estimate.'}</li>
      <li>${LANG==='ar'
        ?'المؤشرات الدولية لقطة واحدة لكل مؤشر بسنة نشر خاصة، وليست سلسلة زمنية؛ لذلك لا تُستخدم لقياس التغير عبر الزمن.'
        :'International indicators are a single observation per index with its own publication year, not a time series, so they are never used to measure change over time.'}</li>
      <li>${LANG==='ar'
        ?'بيانات المحافظات أغلبها أعداد منشآت وخدمات لسنوات 2016–2019، مع سكان 2016–2021 ومحو أمية 2013–2019؛ لا توجد سلاسل طويلة لكل مؤشر.'
        :'Governorate data is mostly facility and service counts for 2016–2019, with population for 2016–2021 and literacy for 2013–2019; long series do not exist for every indicator.'}</li>
      <li>${LANG==='ar'
        ?'فهرس المؤشرات يعلن 57 مؤشرًا بينما يعيد التصفح 50 فقط؛ الفارق موثق ولم يُخترع له بديل.'
        :'The indicator catalogue announces 57 indicators while pagination returns 50; the difference is documented and no substitute was invented.'}</li>
    </ul>
  </div>
  <div class="card">
    <h2>${t('errors_found')}</h2>
    <ol>
      <li>${LANG==='ar'
        ?'وحدة القياس تختلف بين دوريات المؤشر نفسه: الائتمان المحلي شهريًا بالمليون جنيه وسنويًا بالمليار. عولج بتحويل صريح إلى وحدة واحدة قبل أي قسمة، وذُكر التحويل في المعادلة.'
        :'The unit changes between frequencies of the same indicator: monthly domestic credit is in million pounds while the annual series is in billion. Fixed by an explicit conversion before any division, and the conversion is stated in the formula.'}</li>
      <li>${LANG==='ar'
        ?'جداول مكررة على الخادم تحت أسماء مختلفة (قطاع_السكان مقابل السكان_جديد، وقطاع_السياحة مقابل السياحة_جديد) تعيد نفس الصفوف. أُخذ جدول واحد لكل مؤشر ولم تُجمع النسخ.'
        :'Duplicate tables on the server under different names (population sector vs new population, tourism sector vs new tourism) return the same rows. One table per indicator was taken and the copies were never added together.'}</li>
      <li>${LANG==='ar'
        ?'قيم صفرية محصورة بين قيمتين موجبتين في بعض السلاسل، وهي مستحيلة في مؤشرات المخزون. عُرضت كما نشرت ووُسمت بنقطة تستدعي المراجعة (التحليل رقم 114)، ولم تُستبدل بتقدير.'
        :'Zeros sandwiched between two positive values in some series, impossible for stock indicators. They are shown as published and flagged as points to review (analysis 114), never replaced by an estimate.'}</li>
      <li>${LANG==='ar'
        ?'مؤشرات محافظية تظهر لبعض المحافظات فقط في سنة معينة (27 أو 54 أو 81 صفًا بدل 27 لكل سنة)، فالمقارنة الكاملة لا تُجرى إلا على المؤشرات المشتركة.'
        :'Some governorate indicators appear for only part of the governorates in a given year (27, 54 or 81 rows rather than 27 per year), so full comparisons run only on shared indicators.'}</li>
    </ol>
  </div>
  <div class="card">
    <h2>${t('method')}</h2>
    <ul>
      <li>${LANG==='ar'?'لا يُقدَّر رقم ناقص ولا يُستكمل خطيًا؛ السنة الغائبة تبقى فجوة معلنة.':'No missing figure is estimated or linearly filled; an absent year stays a declared gap.'}</li>
      <li>${LANG==='ar'?'لا تُجمع صفوف تخص عدة دول أو عدة سنوات في رقم واحد إلا إذا كان المؤشر تدفقًا شهريًا بنفس الوحدة.':'Rows for several countries or years are never summed into one figure unless the indicator is a monthly flow in a single unit.'}</li>
      <li>${LANG==='ar'?'معدلات نصيب الفرد تُحسب بقسمة العدد على سكان نفس المحافظة ونفس السنة.':'Per-person rates divide the count by the same governorate\'s population in the same year.'}</li>
      <li>${LANG==='ar'?'المعادلات تُطبع بالأرقام المستبدلة، والافتراض يُذكر منفصلًا عن النتيجة.':'Formulas are printed with the numbers substituted, and the assumption is stated separately from the result.'}</li>
      <li>${LANG==='ar'?'الرسوم مكتوبة بـSVG يدويًا داخل الملف، بلا أي مكتبة خارجية، والتطبيق يعمل بلا اتصال بالشبكة.':'Charts are hand-written SVG inside the file, with no external library, and the app runs with no network connection.'}</li>
    </ul>
  </div>`;
}

/* ============ wiring ============ */
function wire(){
  const on = (id, ev, fn) => { const e=document.getElementById(id); if(e) e.addEventListener(ev, fn); };
  on('sel-nat','change', e=>{ SEL_NAT = +e.target.value; SEL_PER=''; SEL_RANGE=0; render(); });
  document.querySelectorAll('[data-per]').forEach(b=>b.onclick=()=>{ SEL_PER=b.dataset.per; render(); });
  document.querySelectorAll('[data-range]').forEach(b=>b.onclick=()=>{ SEL_RANGE=+b.dataset.range; render(); });
  document.querySelectorAll('[data-cmp]').forEach(b=>b.onclick=()=>{ CMP_MODE=b.dataset.cmp; render(); });
  document.querySelectorAll('[data-pc]').forEach(b=>b.onclick=()=>{ CMP_PC = b.dataset.pc==='1'; render(); });
  on('cmp-ind','change', e=>{ CMP_IND=e.target.value; render(); });
  on('cmp-year','change', e=>{ CMP_YEAR=+e.target.value; render(); });
  on('cmp-intl','change', e=>{ CMP_INTL=e.target.value; render(); });
  on('an-sec','change', e=>{ AN_SEC=e.target.value; refreshAn(); });
  on('an-q','input', e=>{ AN_Q=e.target.value; refreshAn(); });
  if(document.getElementById('out-pop')){
    ['s1-pop','s1-g','s1-year','s1-target'].forEach(id=>on(id,'input',simPop)); simPop();
    ['s2-rate','s2-lf','s2-em','s2-target','s2-years'].forEach(id=>on(id,'input',simUn)); simUn();
    ['s3-res','s3-imp','s3-target'].forEach(id=>on(id,'input',simRes)); simRes();
    ['s4-debt','s4-gdp','s4-g','s4-new','s4-target'].forEach(id=>on(id,'input',simDebt)); simDebt();
    ['s5-st','s5-cl','s5-g','s5-target'].forEach(id=>on(id,'input',simCls)); simCls();
    ['s6-ind','s6-year','s6-target'].forEach(id=>on(id,'change',simGap)); simGap();
  }
}
function refreshAn(){
  const list = D.analyses.filter(a=> (AN_SEC==='all'||a.section===AN_SEC) &&
      (!AN_Q || (T(a.t)+' '+T(a.c)+' '+T(a.f)).toLowerCase().includes(AN_Q.toLowerCase())));
  const box = document.getElementById('an-list');
  if(!box) return;
  box.innerHTML = list.map(a=>`<div class="analysis">
    <div class="h"><span class="n">${a.id}</span><span class="t">${esc(T(a.t))}</span><span class="pill">${secName(a.section)}</span></div>
    <div class="figs">${a.figs.map(f=>`<div><div class="l">${esc(T(f.l))}</div><div class="v num">${esc(LANG==='ar'?(f.va||f.v):f.v)}</div>${f.n&&T(f.n)?`<div class="l">${esc(T(f.n))}</div>`:''}</div>`).join('')}</div>
    <div class="block"><div class="k">${t('formula')}</div><div class="formula">${esc(T(a.f))}</div></div>
    <div class="block"><div class="k">${t('assumption')}</div><div class="v">${esc(T(a.a))}</div></div>
    <div class="block"><div class="k">${t('conclusion')}</div><div class="v">${esc(T(a.c))}</div></div>
    <div class="src">${esc(T(a.s))}</div>
  </div>`).join('') || '<div class="card">'+t('no_data')+'</div>';
}

/* ============ boot ============ */
document.addEventListener('DOMContentLoaded', ()=>{
  document.documentElement.lang = LANG;
  document.documentElement.dir = (LANG==='ar')?'rtl':'ltr';
  render();
});
"""
