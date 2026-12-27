JS2 = r"""
/* ============ series screen ============ */
let SEL_NAT = 353, SEL_PER = 'monthly', SEL_RANGE = 0;
function viewSeries(){
  const n = NAT[SEL_NAT];
  const pers = periodsOf(n);
  if(!pers.includes(SEL_PER)) SEL_PER = pers[0];
  const rows = natSeries(n, SEL_PER);
  const show = SEL_RANGE ? rows.slice(-SEL_RANGE) : rows;
  const pts = show.map((r,i)=>[i, r.v]);
  const labels = show.map(r=>r.d);
  const last = rows[rows.length-1], prev = rows[rows.length-2];
  const ch = prev && prev.v ? (last.v/prev.v-1)*100 : null;
  const vals = rows.map(r=>r.v);
  const opts = `<option value="">${LANG==='ar'?'اختر مؤشرًا':'Choose an indicator'}</option>` +
    NATLIST.map(x=>`<option value="${x.id}" ${x.id===SEL_NAT?'selected':''}>${esc(LANG==='ar'?x.ar:x.en)}</option>`).join('');
  const perBtns = pers.map(p=>`<button data-per="${p}" class="${p===SEL_PER?'on':''}">${perLabel(p)}</button>`).join(' ');
  const rng = [[0,'الكل|All'],[60,'آخر 60|Last 60'],[24,'آخر 24|Last 24'],[12,'آخر 12|Last 12']]
    .map(([v,l])=>{const [a,b]=l.split('|');return `<button data-range="${v}" class="${SEL_RANGE===v?'on':''}">${LANG==='ar'?a:b}</button>`;}).join(' ');
  const table = rows.slice(-14).reverse().map(r=>`<tr><td class="num">${esc(r.lab||r.d)}</td><td class="num">${fmtN(r.v,2)}</td><td>${esc(LANG==='ar'?(r.ua||r.u||''):(r.u||''))}</td></tr>`).join('');
  return `
  <div class="card">
    <h1>${t('nav_series')}</h1>
    <div class="grid g2">
      <div><label class="sub">${t('indicator')}</label><select id="sel-nat" style="width:100%;padding:8px;border:1px solid var(--line);border-radius:8px">${opts}</select></div>
      <div><label class="sub">${t('period')}</label><div style="margin-top:6px">${perBtns}</div></div>
    </div>
    <div style="margin-top:10px"><label class="sub">${LANG==='ar'?'المدى':'Range'}</label><div style="margin-top:6px">${rng}</div></div>
    ${expl('ser-ctrl',{
      what:['اختيار المؤشر ودوريته والمدى الزمني المعروض. المؤشرات ذات السلاسل الطويلة تظهر شهريًا أو ربع سنويًا وأيضًا سنويًا.',
            'Choose the indicator, its frequency and the displayed range. Indicators with long histories appear monthly or quarterly as well as annually.'],
      analogy:['مثل اختيار قناة تلفزيونية ثم ضبط المدة التي تشاهدها.',
               'Like picking a channel and then deciding how long a stretch to watch.'],
      source:['الدوريات المعروضة هي التي نشرها المركز فعليًا لكل مؤشر؛ لا تُشتق دورية غير منشورة.',
              'The frequencies offered are those IDSC actually published for each indicator; no frequency is invented.'],
      why:['الدورية تغيّر القراءة: معدل شهري يتقلب أكثر من معدل سنوي لنفس المؤشر.',
           'Frequency changes the reading: a monthly rate swings more than the annual one for the same indicator.']
    })}
  </div>
  <div class="card">
    <h2>${esc(LANG==='ar'?n.ar:n.en)}</h2>
    <div class="sub">${esc(n.src_ar||'')} ${n.src_en?'· '+esc(n.src_en):''} · ${perLabel(SEL_PER)}</div>
    <div class="grid g6" style="margin:10px 0">
      <div class="kpi"><div class="l">${t('latest')}</div><div class="v">${fmtN(last.v,2)}</div><div class="d">${esc(last.lab||last.d)} · ${esc(last.u||'')}</div></div>
      <div class="kpi"><div class="l">${t('change')}</div><div class="v">${ch!==null?fmtPct(ch):'—'}</div><div class="d">${LANG==='ar'?'مقابل القيمة السابقة':'vs previous'}</div></div>
      <div class="kpi"><div class="l">${LANG==='ar'?'أعلى قيمة':'High'}</div><div class="v">${fmtN(Math.max(...vals),2)}</div></div>
      <div class="kpi"><div class="l">${LANG==='ar'?'أدنى قيمة':'Low'}</div><div class="v">${fmtN(Math.min(...vals),2)}</div></div>
      <div class="kpi"><div class="l">${LANG==='ar'?'عدد النقاط':'Points'}</div><div class="v">${rows.length}</div></div>
    </div>
    ${svgLine([{name:'x',points:pts}],{h:320,dots:pts.length<40,xFmt:v=>{const i=Math.round(v);return labels[i]?labels[i].slice(0,7):'';}})}
    ${expl('ser-chart',{
      what:['مسار المؤشر عبر الزمن كما نشره المركز، بلا تنعيم ولا استكمال لسنوات ناقصة.',
            'The indicator path over time exactly as published, with no smoothing and no filling of missing years.'],
      analogy:['مثل رسم نبض القلب: القفزات جزء من المعلومة لا تشويش يُزال.',
               'Like a heart trace: the jumps are part of the information, not noise to remove.'],
      source:['IDSC — '+(LANG==='ar'?n.ar:n.en)+'، '+perLabel(SEL_PER)+'.',
              'IDSC — '+(LANG==='ar'?n.ar:n.en)+', '+perLabel(SEL_PER)+'.'],
      why:['اتجاه السلسلة يحدد إن كانت المقارنة بين نقطتين تعبر عن تحول حقيقي أم مجرد تقلب.',
           'The shape tells you whether a two-point comparison reflects a real shift or just noise.']
    })}
    <h3>${LANG==='ar'?'آخر 14 قيمة':'Last 14 values'}</h3>
    <div class="scroll"><table><thead><tr><th>${t('year')}</th><th>${t('value')}</th><th>${t('unit')}</th></tr></thead><tbody>${table}</tbody></table></div>
    ${expl('ser-table',{
      what:['جدول القيم الأخيرة بالوحدة المنشورة لكل قيمة، لأن بعض السلاسل تغيّر وحدتها بين الدوريَات.',
            'A table of recent values in the unit published for each, because some series change unit between frequencies.'],
      analogy:['مثل قائمة أسعار قديمة وحديثة: لا تقارن جنيهًا بدولار دون تحويل.',
               'Like an old and a new price list: you do not compare pounds with dollars without converting.'],
      source:['نفس السلسلة المعروضة في الرسم، لكن مقروءة رقمًا برقم.',
              'The same series as the chart, read number by number.'],
      why:['يسمح بالتحقق اليدوي من أي رقم يظهر في التحليلات.',
           'It lets you check by hand any number that appears in the analyses.']
    })}
  </div>`;
}

/* ============ comparison screen ============ */
let CMP_MODE='gov', CMP_IND='عدد مراكز الشباب', CMP_YEAR=null, CMP_PC=false, CMP_INTL=null;
function govIndex(){
  const idx = {};
  GOV.forEach(r=>{ const k=r.i+'|'+r.y; (idx[k]=idx[k]||{})[r.g]=r.v; });
  return idx;
}
function viewCompare(){
  if(CMP_MODE==='gov'){
    const idx = govIndex();
    const inds = [...new Set(GOV.map(r=>r.i))].sort((a,b)=>a.localeCompare(b,'ar'));
    if(!inds.includes(CMP_IND)) CMP_IND = inds[0];
    const years = [...new Set(GOV.filter(r=>r.i===CMP_IND).map(r=>r.y))].sort();
    if(!CMP_YEAR || !years.includes(CMP_YEAR)) CMP_YEAR = years[years.length-1];
    const d = idx[CMP_IND+'|'+CMP_YEAR] || {};
    let items = Object.entries(d).map(([g,v])=>{
      const p = (GOVPOP[g]||{})[String(CMP_YEAR)];
      const value = CMP_PC && p ? v/p*100000 : v;
      return {label: govName(g), value: value, raw: v, pop: p};
    }).sort((a,b)=>b.value-a.value);
    const total = items.reduce((s,i)=>s+i.raw,0);
    const top3 = items.slice(0,3).reduce((s,i)=>s+i.raw,0);
    const hhi = items.reduce((s,i)=>s+Math.pow(i.raw/(total||1)*100,2),0);
    const chart = svgBars(items.slice(0,12), {padL: LANG==='ar'?150:120, w:720});
    const rows = items.map(i=>`<tr><td>${esc(i.label)}</td><td class="num">${fmtN(i.raw)}</td>
      <td class="num">${i.pop?fmtN(i.pop):'—'}</td>
      <td class="num">${i.pop?fmtN(i.raw/i.pop*100000,1):'—'}</td></tr>`).join('');
    const optInd = inds.map(i=>`<option value="${esc(i)}" ${i===CMP_IND?'selected':''}>${esc(LANG==='ar'?i:(GOV.find(r=>r.i===i)||{}).ien||i)}</option>`).join('');
    const optY = years.map(y=>`<option value="${y}" ${y===CMP_YEAR?'selected':''}>${y}</option>`).join('');
    return `
    <div class="card">
      <h1>${t('nav_compare')}</h1>
      <div style="margin-bottom:10px">
        <button data-cmp="gov" class="${CMP_MODE==='gov'?'on':''}">${t('gov_mode')}</button>
        <button data-cmp="intl" class="${CMP_MODE==='intl'?'on':''}">${t('intl_mode')}</button>
      </div>
      <div class="grid g2">
        <div><label class="sub">${t('indicator')}</label><select id="cmp-ind" style="width:100%;padding:8px;border:1px solid var(--line);border-radius:8px">${optInd}</select></div>
        <div><label class="sub">${t('year')}</label><select id="cmp-year" style="width:100%;padding:8px;border:1px solid var(--line);border-radius:8px">${optY}</select></div>
      </div>
      <div style="margin-top:10px">
        <button data-pc="0" class="${!CMP_PC?'on':''}">${t('raw')}</button>
        <button data-pc="1" class="${CMP_PC?'on':''}">${t('per_capita')}</button>
      </div>
      ${expl('cmp-ctrl',{
        what:['مقارنة مؤشر واحد بين محافظات مصر في سنة محددة، إما بالعدد الخام أو بعد قسمته على سكان المحافظة.',
              'One indicator compared across Egypt\'s governorates in a given year, either as a raw count or divided by the governorate population.'],
        analogy:['مثل مقارنة عدد الأفران في مدينة كبيرة وأخرى صغيرة: العدد وحده يظلم الصغيرة، والقسمة على السكان تنصفها.',
                 'Like comparing bakeries in a big and a small city: the raw count is unfair to the small one, dividing by population is not.'],
        source:['جداول مؤشرات المحافظات من خدمة GIS الرسمية للمركز، والسكان من جدول مؤشرات المحافظات لنفس السنة.',
                'Governorate indicator tables from IDSC\'s official GIS service, with population from the same year\'s table.'],
        why:['القرار الخدمي يعتمد على نصيب الفرد لا على العدد الكلي.',
             'Service decisions depend on provision per person, not on the total count.']
      })}
    </div>
    <div class="card">
      <h2>${esc(LANG==='ar'?CMP_IND:(GOV.find(r=>r.i===CMP_IND)||{}).ien||CMP_IND)} — ${CMP_YEAR}</h2>
      <div class="grid g6">
        <div class="kpi"><div class="l">${LANG==='ar'?'الإجمالي':'Total'}</div><div class="v">${fmtN(total)}</div></div>
        <div class="kpi"><div class="l">${LANG==='ar'?'حصة أعلى 3':'Top-3 share'}</div><div class="v">${fmtN(total?top3/total*100:0,1)}%</div></div>
        <div class="kpi"><div class="l">HHI</div><div class="v">${fmtN(hhi,0)}</div></div>
        <div class="kpi"><div class="l">${LANG==='ar'?'عدد المحافظات':'Governorates'}</div><div class="v">${items.length}</div></div>
      </div>
      ${chart}
      ${expl('cmp-chart',{
        what:['أعلى 12 محافظة في المؤشر المختار، مرتبة تنازليًا؛ والمؤشرات الثلاثة أعلى الرسم تقيس التركز.',
              'The top 12 governorates for the chosen indicator, sorted; the three figures above measure concentration.'],
        analogy:['مثل ترتيب فروع سلسلة حسب المبيعات: يعرفك أين تتركز الشبكة.',
                 'Like ranking a chain\'s branches by sales: it shows where the network is concentrated.'],
        source:['حُسبت من صفوف المؤشر المختار في السنة المختارة فقط.',
                'Computed from the chosen indicator\'s rows in the chosen year only.'],
        why:['حصة أعلى 3 وHHI يكشفان إن كانت الخدمة موزعة أم محصورة في محافظات قليلة.',
             'Top-3 share and HHI reveal whether the service is spread out or confined to a few governorates.']
      })}
      <div class="scroll"><table><thead><tr><th>${t('governorate')}</th><th>${t('value')}</th>
        <th>${LANG==='ar'?'السكان':'Population'}</th><th>${LANG==='ar'?'لكل 100 ألف':'Per 100,000'}</th></tr></thead>
        <tbody>${rows}</tbody></table></div>
    </div>`;
  }
  // international
  const inds = D.intl.indicators.slice().sort();
  if(!CMP_INTL || !inds.includes(CMP_INTL)) CMP_INTL = inds.find(i=>i.indexOf('GlobalCompetitiveness')>=0) || inds[0];
  const rows = D.intl.rows.filter(r=>r[0]===CMP_INTL && r[3]!==null);
  const byC = {}; rows.forEach(r=>{ byC[r[2]] = r; });
  const NEIGH = ['Egypt','Saudi Arabia','Morocco','Jordan','Turkiye','South Africa'];
  const top = rows.slice().sort((a,b)=>b[3]-a[3]).slice(0,6);
  const sel = new Set([...NEIGH, ...top.map(r=>r[2])]);
  let items = [...sel].filter(c=>byC[c]).map(c=>({label:LANG==='ar'?c:c, value:byC[c][3], rank:byC[c][4], n:byC[c][5], color: c==='Egypt'?'#b4552d':'#0f6b5c'}));
  items.sort((a,b)=>b.value-a.value);
  const egy = byC['Egypt'];
  const optIntl = inds.map(i=>`<option value="${esc(i)}" ${i===CMP_INTL?'selected':''}>${esc(i)}</option>`).join('');
  const tbl = items.map(i=>`<tr><td>${esc(i.label)}</td><td class="num">${fmtN(i.value,2)}</td><td class="num">${i.rank||'—'}</td><td class="num">${i.n||'—'}</td></tr>`).join('');
  return `
  <div class="card">
    <h1>${t('nav_compare')}</h1>
    <div style="margin-bottom:10px">
      <button data-cmp="gov" class="${CMP_MODE==='gov'?'on':''}">${t('gov_mode')}</button>
      <button data-cmp="intl" class="${CMP_MODE==='intl'?'on':''}">${t('intl_mode')}</button>
    </div>
    <label class="sub">${t('indicator')}</label>
    <select id="cmp-intl" style="width:100%;padding:8px;border:1px solid var(--line);border-radius:8px">${optIntl}</select>
    ${expl('intl-ctrl',{
      what:['مؤشرات دولية يجمعها المركز ويقارن بها مصر مع دول العالم، مع ترتيب مصر وعدد الدول المشمولة.',
            'International indices compiled by IDSC comparing Egypt with the world, with Egypt\'s rank and the number of countries covered.'],
      analogy:['مثل جدول ترتيب دوري رياضي: المركز يهم، لكن عدد الفرق يغيّر معنى المركز.',
               'Like a league table: the position matters, but the number of teams changes what the position means.'],
      source:['جدول المؤشرات الدولية في خدمة GIS للمركز؛ كل مؤشر له سنة نشر خاصة به.',
              'IDSC\'s international indicators table on its GIS service; each index carries its own publication year.'],
      why:['الترتيب وحده مضلل: المركز 40 من 200 ليس كالمركز 40 من 50.',
           'A rank alone misleads: 40th of 200 is not the same as 40th of 50.']
    })}
  </div>
  <div class="card">
    <h2>${esc(CMP_INTL)}</h2>
    ${egy?`<div class="grid g6">
      <div class="kpi"><div class="l">${LANG==='ar'?'قيمة مصر':'Egypt value'}</div><div class="v">${fmtN(egy[3],2)}</div></div>
      <div class="kpi"><div class="l">${t('rank')}</div><div class="v">${egy[4]||'—'}</div><div class="d">${t('of')} ${egy[5]||'—'}</div></div>
      <div class="kpi"><div class="l">${LANG==='ar'?'النسبة المئوية':'Percentile'}</div><div class="v">${egy[4]&&egy[5]?fmtN((egy[5]-egy[4]+1)/egy[5]*100,1):'—'}%</div></div>
    </div>`:'<div class="err">'+t('no_data')+'</div>'}
    ${svgBars(items,{padL:LANG==='ar'?150:130})}
    ${expl('intl-chart',{
      what:['قيمة مصر ودول الجوار والخمس دول الأعلى في المؤشر المختار، مع الترتيب وعدد الدول.',
            'Egypt, its neighbours and the five top countries on the chosen index, with rank and country count.'],
      analogy:['مثل مقارنة درجات طلاب من صفوف مختلفة: تحتاج معرفة عدد طلاب كل صف قبل الحكم.',
               'Like comparing marks across classes: you need each class size before judging.'],
      source:['صفوف المؤشر المختار فقط، دون دمج مؤشرات مختلفة في رسم واحد.',
              'Rows of the chosen index only, never mixing different indices in one chart.'],
      why:['يقيس المسافة بين مصر وأقرب منافسيها الإقليميين في نفس المؤشر.',
           'It measures the distance between Egypt and its regional peers on the same index.']
    })}
    <div class="scroll"><table><thead><tr><th>${t('country')}</th><th>${t('value')}</th><th>${t('rank')}</th><th>${LANG==='ar'?'عدد الدول':'Countries'}</th></tr></thead><tbody>${tbl}</tbody></table></div>
  </div>`;
}
"""
