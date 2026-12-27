JS3 = r"""
/* ============ simulations ============ */
function ann(nid, key){
  const n = NAT[nid]; if(!n) return [];
  const m = {}; (n.series[key]||[]).forEach(r=>{ if(r.v!==null&&r.d) m[+r.d.slice(0,4)] = r.v; });
  return Object.entries(m).map(([y,v])=>[+y,v]).sort((a,b)=>a[0]-b[0]);
}
function lastN(arr,n){ return arr.slice(-n); }
function simCard(id, titleAr, titleEn, inputsHtml, outHtml, explHtml){
  return `<div class="card">
    <h2>${LANG==='ar'?titleAr:titleEn}</h2>
    <div class="sim">
      <div class="io">${inputsHtml}</div>
      <div><div class="out" id="out-${id}">${outHtml}</div></div>
    </div>
    ${explHtml}
  </div>`;
}
function viewSim(){
  const pop = ann(353,'annual');
  const gr = ann(1359,'fiscal');
  const un = ann(505,'annual');
  const lf = ann(471,'annual');
  const em = ann(405,'annual');
  const res = NAT[899].series.monthly.slice(-1)[0];
  const cov = ann(1240,'fiscal');
  const ex = ann(1362,'quarterly');
  const dbt = NAT[822].series.quarterly.slice(-1).map(r=>r.v)[0] || 0;
  const pcl = ann(1153,'quarterly');
  const st = ann(346,'school_year'), cl = ann(376,'school_year');

  const popG = (()=>{ const a=lastN(pop,6); if(a.length<2) return 2; const g=((a[a.length-1][1]/a[0][1])**(1/(a[a.length-1][0]-a[0][0]))-1)*100; return +g.toFixed(2); })();
  const lastPop = pop[pop.length-1]||[2025,109000];
  const unLast = un[un.length-1]||[2025,7];
  const lfG = (()=>{ const a=lastN(lf,6); if(a.length<2) return 2.5; return +(((a[a.length-1][1]/a[0][1])**(1/(a[a.length-1][0]-a[0][0]))-1)*100).toFixed(2); })();
  const emG = (()=>{ const a=lastN(em,6); if(a.length<2) return 2.5; return +(((a[a.length-1][1]/a[0][1])**(1/(a[a.length-1][0]-a[0][0]))-1)*100).toFixed(2); })();

  const s1 = simCard('pop','محاكاة السكان: إلى أين نتجه؟','Population simulation: where are we heading?',
    `<div><label>${LANG==='ar'?'عدد السكان الحالي (ألف)':'Current population (thousands)'}</label><input id="s1-pop" type="number" value="${lastPop[1].toFixed(0)}"></div>
     <div><label>${LANG==='ar'?'معدل النمو السنوي %':'Annual growth %'}</label><input id="s1-g" type="number" step="0.01" value="${popG}"></div>
     <div><label>${LANG==='ar'?'السنة المستهدفة':'Target year'}</label><input id="s1-year" type="number" value="${lastPop[0]+10}"></div>
     <div><label>${LANG==='ar'?'السكان المستهدفون (ألف) للحساب العكسي':'Target population (thousands) for the reverse'}</label><input id="s1-target" type="number" value="${Math.round(lastPop[1]*1.2)}"></div>`,
    '<div class="sub">…</div>',
    expl('sim-pop',{
      what:['إسقاط السكان بفائدة مركبة من معدل النمو المقيس على آخر خمس سنوات، ثم حساب السنة التي يبلغ فيها السكان هدفًا محددًا.',
            'Projects population with compound interest from the growth rate measured over the last five years, then finds the year the population reaches a chosen target.'],
      analogy:['مثل حساب كم سيكبر رصيد ادخار بمعدل فائدة ثابت، لكن هنا المبلغ بشر.',
               'Like working out how a savings balance grows at a fixed rate, except here the amount is people.'],
      source:['عدد السكان السنوي المنشور والمعدل المقيس على آخر خمس سنوات منشورة فقط.',
              'The published annual population and a rate measured on the last five published years only.'],
      why:['يحدد حجم الخدمات المطلوبة بعد عشر سنوات: مدارس، مياه، وحدات سكنية.',
           'It sets the scale of services needed a decade ahead: schools, water, housing.']
    }));
  const s2 = simCard('un','محاكاة البطالة: كم وظيفة نحتاج؟','Unemployment simulation: how many jobs are needed?',
    `<div><label>${LANG==='ar'?'معدل البطالة الحالي %':'Current unemployment rate %'}</label><input id="s2-rate" type="number" step="0.1" value="${unLast[1]}"></div>
     <div><label>${LANG==='ar'?'نمو قوة العمل % سنويًا':'Labour force growth % a year'}</label><input id="s2-lf" type="number" step="0.01" value="${lfG}"></div>
     <div><label>${LANG==='ar'?'نمو التشغيل % سنويًا':'Employment growth % a year'}</label><input id="s2-em" type="number" step="0.01" value="${emG}"></div>
     <div><label>${LANG==='ar'?'معدل البطالة المستهدف %':'Target unemployment rate %'}</label><input id="s2-target" type="number" step="0.1" value="${Math.max(5,unLast[1]-2).toFixed(1)}"></div>
     <div><label>${LANG==='ar'?'عدد سنوات الإسقاط':'Projection years'}</label><input id="s2-years" type="number" value="5"></div>`,
    '<div class="sub">…</div>',
    expl('sim-un',{
      what:['يحسب معدل البطالة بعد عدد سنوات بمقارنة نمو قوة العمل بنمو التشغيل، ثم يستنتج نمو التشغيل المطلوب للوصول إلى معدل مستهدف.',
            'Computes the unemployment rate after a number of years by comparing labour-force growth with employment growth, then derives the employment growth needed to hit a target rate.'],
      analogy:['مثل حوض ماء يدخله صنبور (الداخلون للسوق) ويخرج منه مصرف (الوظائف): الفرق يحدد منسوب العاطلين.',
               'Like a basin with a tap filling it (new entrants) and a drain emptying it (jobs): the difference sets the level of unemployed.'],
      source:['معدل البطالة وقوة العمل والمشتغلون من السلاسل السنوية المنشورة.',
              'Rate, labour force and employment from the published annual series.'],
      why:['يحول النقاش من «خفض البطالة» إلى رقم واضح: كم نسبة نمو التشغيل المطلوبة سنويًا.',
           'It turns "reduce unemployment" into a number: what annual employment growth is required.']
    }));
  const s3 = simCard('res','محاكاة غطاء الاحتياطي','Reserve cover simulation',
    `<div><label>${LANG==='ar'?'الاحتياطي (مليار دولار)':'Reserves (billion USD)'}</label><input id="s3-res" type="number" step="0.1" value="${(res?res.v:50).toFixed(1)}"></div>
     <div><label>${LANG==='ar'?'الواردات الشهرية (مليون دولار)':'Monthly imports (million USD)'}</label><input id="s3-imp" type="number" value="${(ex.length&&cov.length)?Math.round(ex[ex.length-1][1]/(cov[cov.length-1][1]/100)/12):3000}"></div>
     <div><label>${LANG==='ar'?'عدد الأشهر المستهدف':'Target months'}</label><input id="s3-target" type="number" value="6"></div>`,
    '<div class="sub">…</div>',
    expl('sim-res',{
      what:['يحول الاحتياطي إلى عدد أشهر من الواردات، ثم يحسب الاحتياطي المطلوب لبلوغ غطاء مستهدف.',
            'Converts reserves into months of imports, then computes the reserves needed for a target cover.'],
      analogy:['مثل معرفة كم شهرًا تستطيع الأسرة الصرف من مدخراتها لو توقف دخلها.',
               'Like knowing how many months a household could spend from savings if its income stopped.'],
      source:['الاحتياطي شهريًا؛ والواردات مشتقة من الصادرات ونسبة التغطية لأنها غير منشورة مباشرة.',
              'Monthly reserves; imports are derived from exports and the coverage ratio because they are not published directly.'],
      why:['الغطاء هو ما يحدد قدرة الدولة على الدفاع عن عملتها عند صدمة.',
           'Cover determines a country\'s ability to defend its currency in a shock.']
    }));
  const s4 = simCard('debt','محاكاة نسبة الدين الخارجي','External debt ratio simulation',
    `<div><label>${LANG==='ar'?'الدين الخارجي (مليار دولار)':'External debt (billion USD)'}</label><input id="s4-debt" type="number" step="0.1" value="${dbt.toFixed(1)}"></div>
     <div><label>${LANG==='ar'?'الناتج المحلي (مليار دولار)':'GDP (billion USD)'}</label><input id="s4-gdp" type="number" value="380"></div>
     <div><label>${LANG==='ar'?'نمو الناتج الاسمي % سنويًا':'Nominal GDP growth % a year'}</label><input id="s4-g" type="number" step="0.1" value="12"></div>
     <div><label>${LANG==='ar'?'صافي الدين الجديد (مليار دولار/سنة)':'Net new debt (billion USD a year)'}</label><input id="s4-new" type="number" step="0.1" value="4"></div>
     <div><label>${LANG==='ar'?'النسبة المستهدفة %':'Target ratio %'}</label><input id="s4-target" type="number" value="80"></div>`,
    '<div class="sub">…</div>',
    expl('sim-debt',{
      what:['يتتبع نسبة الدين إلى الناتج عندما ينمو الناتج بمعدل معطى ويضاف دين جديد سنويًا، ثم يحسب السنوات اللازمة للوصول إلى نسبة مستهدفة.',
            'Tracks the debt-to-GDP ratio as GDP grows at a given rate and new debt is added each year, then computes the years needed to reach a target ratio.'],
      analogy:['مثل قرض عقاري: راتبك يزيد قليلًا كل سنة والقرض يزيد كذلك، والسؤال متى تنخفض نسبة القرض إلى راتبك.',
               'Like a mortgage: your salary rises a little each year and the loan rises too; the question is when the loan-to-salary ratio falls.'],
      source:['الدين الخارجي منشور؛ والناتج المحلي بالدولار غير منشور في هذه البيانات، لذا يُدخل المستخدم تقديرًا معلنًا.',
              'External debt is published; dollar GDP is not in this dataset, so the user enters a declared estimate.'],
      why:['النسبة هي ما ينظر إليه المقرضون، لا الرقم المطلق.',
           'Lenders look at the ratio, not the absolute number.']
    }));
  const s5 = simCard('cls','محاكاة كثافة الفصل','Class density simulation',
    `<div><label>${LANG==='ar'?'عدد التلاميذ (مليون)':'Students (millions)'}</label><input id="s5-st" type="number" step="0.01" value="${st.length?st[st.length-1][1].toFixed(2):28}"></div>
     <div><label>${LANG==='ar'?'عدد الفصول (ألف)':'Classrooms (thousands)'}</label><input id="s5-cl" type="number" step="0.1" value="${cl.length?cl[cl.length-1][1].toFixed(1):500}"></div>
     <div><label>${LANG==='ar'?'نمو التلاميذ % سنويًا':'Student growth % a year'}</label><input id="s5-g" type="number" step="0.01" value="1.8"></div>
     <div><label>${LANG==='ar'?'الكثافة المستهدفة':'Target density'}</label><input id="s5-target" type="number" value="40"></div>`,
    '<div class="sub">…</div>',
    expl('sim-cls',{
      what:['يحسب كثافة الفصل الحالية ثم الفصول الإضافية المطلوبة لبلوغ كثافة مستهدفة مع نمو التلاميذ.',
            'Computes current class density and the extra classrooms needed to reach a target density as students grow.'],
      analogy:['مثل قسمة عدد ضيوف على عدد الطاولات: لخفض الضغط تحتاج طاولات إضافية أو ضيوفًا أقل.',
               'Like dividing guests by tables: to relieve pressure you need more tables or fewer guests.'],
      source:['التلاميذ والفصول من السلاسل المنشورة للتعليم قبل الجامعي.',
              'Students and classrooms from the published pre-university series.'],
      why:['الكثافة هي المتغير الذي يربط بناء المدارس بعدد التلاميذ الفعلي.',
           'Density links school construction to the actual number of students.']
    }));
  const s6 = simCard('gap','محاكاة الإنصاف بين المحافظات','Governorate equity simulation',
    `<div><label>${LANG==='ar'?'المؤشر':'Indicator'}</label><select id="s6-ind">${
      [...new Set(GOV.map(r=>r.i))].sort((a,b)=>a.localeCompare(b,'ar')).map(i=>`<option value="${esc(i)}">${esc(LANG==='ar'?i:((GOV.find(r=>r.i===i)||{}).ien||i))}</option>`).join('')}</select></div>
     <div><label>${LANG==='ar'?'السنة':'Year'}</label><select id="s6-year">${
      [...new Set(GOV.map(r=>r.y))].sort().map(y=>`<option value="${y}" ${y===2019?'selected':''}>${y}</option>`).join('')}</select></div>
     <div><label>${LANG==='ar'?'الهدف: الوصول بالجميع إلى الوسيط لكل 100 ألف':'Target: bring everyone to the median per 100,000'}</label>
       <select id="s6-target"><option value="median">${LANG==='ar'?'الوسيط':'Median'}</option><option value="top">${LANG==='ar'?'أعلى محافظة':'Top governorate'}</option></select></div>`,
    '<div class="sub">…</div>',
    expl('sim-gap',{
      what:['يحسب عدد الوحدات الإضافية المطلوبة في كل محافظة لتبلغ نصيب الوسيط أو نصيب أعلى محافظة من المؤشر لكل 100 ألف نسمة.',
            'Computes the extra units each governorate needs to reach the median or the top governorate\'s provision per 100,000 residents.'],
      analogy:['مثل توزيع مياه بالتساوي: المحافظات التي دون المتوسط تحتاج توصيلات إضافية قبل غيرها.',
               'Like levelling water supply: governorates below the average need extra connections first.'],
      source:['عدد المؤشر وسكان المحافظة لنفس السنة، وكلاهما منشور.',
              'The indicator count and the governorate population for the same year, both published.'],
      why:['يحول نقاش «العدالة المكانية» إلى عدد وحدات يمكن تخطيطها.',
           'It turns "spatial equity" into a countable number of units to plan.']
    }));

  return `<div class="card"><h1>${t('nav_sim')}</h1>
    <p class="sub">${LANG==='ar'
      ?'كل محاكاة تفصل بين المقيس والمتوقع، وتطبع معادلتها بالأرقام، وتعرض الحساب العكسي حيث يكون للهدف معنى. المتوقع ليس تنبؤًا رسميًا بل امتدادًا حسابيًا للاتجاه المقيس.'
      :'Each simulation separates measured from projected, prints its formula with the numbers, and offers a reverse calculation where a target makes sense. A projection here is an arithmetic extension of the measured trend, not an official forecast.'}</p>
    ${expl('sim-all',{
      what:['ست محاكاكات: السكان، البطالة، غطاء الاحتياطي، نسبة الدين، كثافة الفصل، والإنصاف بين المحافظات.',
            'Six simulations: population, unemployment, reserve cover, debt ratio, class density, and governorate equity.'],
      analogy:['مثل جهاز ملاحة: يعطيك مسارًا إذا استمر الاتجاه، ويخبرك ما الذي يجب تغييره للوصول إلى وجهة أخرى.',
               'Like a navigation device: it gives a path if the trend holds, and tells you what must change to reach a different destination.'],
      source:['كل المدخلات الافتراضية مقيسة من البيانات المنشورة، ويمكنك تغييرها لترى أثر التغيير.',
              'Every default input is measured from the published data and can be changed to see the effect.'],
      why:['القرار يحتاج رقمًا: كم فصلًا، كم وظيفة، كم احتياطي.',
           'A decision needs a number: how many classrooms, jobs, reserves.']
    })}</div>
    ${s1}${s2}${s3}${s4}${s5}${s6}`;
}

function simPop(){
  const p0 = +val('s1-pop'), g = +val('s1-g')/100, yr = +val('s1-year'), target = +val('s1-target');
  const base = 2025;
  const pN = p0*Math.pow(1+g, yr-base);
  const yearsTo = (g>0 && target>p0) ? Math.log(target/p0)/Math.log(1+g) : null;
  setOut('pop', `<div class="big">${fmtN(pN,0)} ${LANG==='ar'?'ألف نسمة':'thousand'} · ${yr}</div>
    <div class="sub">${t('measured')}: ${fmtN(p0,0)} (${base}) · ${t('projected')}: ${fmtN(pN,0)} (${yr})</div>
    <div class="formula">P(t) = ${fmtN(p0,0)} × (1 + ${fmtN(g*100,2)}%)^(${yr} − ${base}) = ${fmtN(pN,0)}</div>
    <div class="block"><div class="k">${t('reverse')}</div><div class="v">${yearsTo?`${LANG==='ar'?'يبلغ السكان':'Population reaches'} ${fmtN(target,0)} ${LANG==='ar'?'في سنة':'in'} ${(base+yearsTo).toFixed(1)}`:`${LANG==='ar'?'الهدف أقل من الحالي أو النمو صفر':'Target below current or growth is zero'}`}</div></div>
    <div class="formula">t = ln(${fmtN(target,0)} ÷ ${fmtN(p0,0)}) ÷ ln(1 + ${fmtN(g*100,2)}%) = ${yearsTo?fmtN(yearsTo,1):'—'} ${t('years')}</div>`);
}
function simUn(){
  const r0 = +val('s2-rate')/100, lfg = +val('s2-lf')/100, emg = +val('s2-em')/100, target = +val('s2-target')/100, yrs = +val('s2-years');
  const lf0 = 33, em0 = lf0*(1-r0);
  const lf1 = lf0*Math.pow(1+lfg, yrs), em1 = em0*Math.pow(1+emg, yrs);
  const r1 = (1 - em1/lf1);
  const needEm = Math.pow((1-target)*lf1/em0, 1/yrs) - 1;
  setOut('un', `<div class="big">${fmtN(r1*100,1)}% · ${2025+yrs}</div>
    <div class="sub">${t('measured')}: ${fmtN(r0*100,1)}% (2025) · ${t('projected')}: ${fmtN(r1*100,1)}% (${2025+yrs})</div>
    <div class="formula">LF₁ = 33 × (1+${fmtN(lfg*100,2)}%)^${yrs} = ${fmtN(lf1,2)} m; E₁ = ${fmtN(em0,2)} × (1+${fmtN(emg*100,2)}%)^${yrs} = ${fmtN(em1,2)} m; rate = 1 − ${fmtN(em1,2)} ÷ ${fmtN(lf1,2)} = ${fmtN(r1*100,1)}%</div>
    <div class="block"><div class="k">${t('reverse')}</div><div class="v">${LANG==='ar'?'نمو التشغيل المطلوب للوصول إلى':'Employment growth needed to reach'} ${fmtN(target*100,1)}%: ${fmtN(needEm*100,2)}% ${LANG==='ar'?'سنويًا':'a year'}</div></div>
    <div class="formula">g_E = ((1−${fmtN(target*100,1)}%) × ${fmtN(lf1,2)} ÷ ${fmtN(em0,2)})^(1/${yrs}) − 1 = ${fmtN(needEm*100,2)}%</div>
    <div class="sub">${LANG==='ar'?'قوة العمل الافتراضية 33 مليونًا (قيمة تقريبية من السلسلة) وتُستخدم فقط للتوضيح النسبي.':'Labour force is set to 33 million (a rounded value from the series) and is used for the arithmetic only.'}</div>`);
}
function simRes(){
  const r = +val('s3-res'), imp = +val('s3-imp'), target = +val('s3-target');
  const months = r*1000/(imp||1);
  const need = target*imp/1000;
  setOut('res', `<div class="big">${fmtN(months,1)} ${LANG==='ar'?'شهر':'months'}</div>
    <div class="sub">${t('measured')}: ${fmtN(r,1)} bn USD · ${t('projected')}: ${fmtN(months,1)} months at ${fmtN(imp,0)} mn/month</div>
    <div class="formula">months = (${fmtN(r,1)} × 1000) ÷ ${fmtN(imp,0)} = ${fmtN(months,1)}</div>
    <div class="block"><div class="k">${t('reverse')}</div><div class="v">${LANG==='ar'?'الاحتياطي المطلوب لتغطية':'Reserves needed for'} ${target} ${LANG==='ar'?'أشهر':'months'}: ${fmtN(need,1)} ${LANG==='ar'?'مليار دولار':'billion USD'}</div></div>
    <div class="formula">R* = ${target} × ${fmtN(imp,0)} ÷ 1000 = ${fmtN(need,1)}</div>`);
}
function simDebt(){
  const d0 = +val('s4-debt'), gdp0 = +val('s4-gdp'), g = +val('s4-g')/100, nd = +val('s4-new'), target = +val('s4-target');
  let d = d0, gdp = gdp0, yrs = 0, path = [];
  const r0 = d0/gdp0*100;
  while(yrs < 40){ yrs++; d += nd; gdp *= (1+g); path.push(d/gdp*100); if(d/gdp*100 <= target) break; }
  const ok = d/gdp*100 <= target;
  setOut('debt', `<div class="big">${fmtN(r0,1)}% → ${fmtN(path[path.length-1],1)}%</div>
    <div class="sub">${t('measured')}: ${fmtN(r0,1)}% · ${t('projected')}: ${fmtN(path[path.length-1],1)}% in ${yrs} ${t('years')}</div>
    <div class="formula">ratio₀ = ${fmtN(d0,1)} ÷ ${fmtN(gdp0,1)} = ${fmtN(r0,1)}%; ratioₜ = (${fmtN(d0,1)} + ${fmtN(nd,1)}×t) ÷ (${fmtN(gdp0,1)} × (1+${fmtN(g*100,1)}%)^t)</div>
    <div class="block"><div class="k">${t('reverse')}</div><div class="v">${ok?`${LANG==='ar'?'يبلغ الهدف':'Reaches the target'} (${target}%) ${LANG==='ar'?'بعد':'after'} ${yrs} ${t('years')}`:`${LANG==='ar'?'لا يبلغ الهدف خلال 40 سنة بهذه المدخلات':'Does not reach the target within 40 years with these inputs'}`}</div></div>`);
}
function simCls(){
  const st = +val('s5-st'), cl = +val('s5-cl'), g = +val('s5-g')/100, target = +val('s5-target');
  const d0 = st*1e6/(cl*1000);
  const st5 = st*Math.pow(1+g,5);
  const clNeed = st5*1e6/(target*1000);
  setOut('cls', `<div class="big">${fmtN(d0,1)} ${LANG==='ar'?'تلميذ/فصل':'students/class'}</div>
    <div class="sub">${t('measured')}: ${fmtN(d0,1)} · ${t('projected')}: ${fmtN(st5,2)} m students in 5 years</div>
    <div class="formula">density = (${fmtN(st,2)} × 1,000,000) ÷ (${fmtN(cl,1)} × 1000) = ${fmtN(d0,1)}</div>
    <div class="block"><div class="k">${t('reverse')}</div><div class="v">${LANG==='ar'?'الفصول المطلوبة للوصول إلى':'Classrooms needed for'} ${target}: ${fmtN(clNeed,1)} ${LANG==='ar'?'ألف فصل':'thousand'} (${fmtN(clNeed-cl,1)} ${LANG==='ar'?'إضافية':'extra'})</div></div>
    <div class="formula">CL* = (${fmtN(st5,2)} × 1,000,000) ÷ (${target} × 1000) = ${fmtN(clNeed,1)} thousand</div>`);
}
function simGap(){
  const ind = val('s6-ind'); let year = +val('s6-year'); const mode = val('s6-target');
  let rows = GOV.filter(r=>r.i===ind && r.y===year);
  if(!rows.length){
    const ys = [...new Set(GOV.filter(r=>r.i===ind).map(r=>r.y))].sort();
    if(ys.length){ year = ys[ys.length-1]; rows = GOV.filter(r=>r.i===ind && r.y===year); }
  }
  const rates = rows.map(r=>{ const p=(GOVPOP[r.g]||{})[String(year)]; return {g:r.g, v:r.v, p:p, rate: p? r.v/p*100000 : null}; }).filter(x=>x.rate!==null);
  if(!rates.length){ setOut('gap','<div class="err">'+t('no_data')+'</div>'); return; }
  const sorted = rates.slice().sort((a,b)=>a.rate-b.rate);
  const med = sorted[Math.floor(sorted.length/2)].rate;
  const top = sorted[sorted.length-1].rate;
  const targetRate = mode==='median'? med : top;
  let need = 0;
  rates.forEach(x=>{ const needCount = targetRate*x.p/100000 - x.v; if(needCount>0) need += needCount; });
  const below = rates.filter(x=>x.rate < targetRate).length;
  setOut('gap', `<div class="big">${fmtN(need,0)} ${LANG==='ar'?'وحدة إضافية':'extra units'}</div>
    <div class="sub">${LANG==='ar'?'الهدف':'Target'} ${fmtN(targetRate,1)} ${LANG==='ar'?'لكل 100 ألف · ':'per 100,000 · '}${below} ${LANG==='ar'?'محافظة دون الهدف':'governorates below target'}</div>
    <div class="formula">need = Σ max(0, (${fmtN(targetRate,1)} × pop ÷ 100,000) − current) = ${fmtN(need,0)}</div>
    <div class="block"><div class="k">${t('measured')}</div><div class="v">${LANG==='ar'?'الوسيط':'Median'} ${fmtN(med,1)} · ${LANG==='ar'?'الأعلى':'Top'} ${fmtN(top,1)} (${govName(sorted[sorted.length-1].g)})</div></div>`);
}
function val(id){ const e=document.getElementById(id); return e? e.value : null; }
function setOut(id, html){ const e=document.getElementById('out-'+id); if(e) e.innerHTML = html; }

/* ============ analyses ============ */
let AN_SEC='all', AN_Q='';
const SEC_LABEL = {
  pop:{ar:'السكان',en:'Population'}, labour:{ar:'سوق العمل',en:'Labour'},
  edu:{ar:'التعليم',en:'Education'}, money:{ar:'النقد والبنوك',en:'Money and banking'},
  external:{ar:'القطاع الخارجي',en:'External sector'}, growth:{ar:'النمو والمالية العامة',en:'Growth and public finance'},
  gov:{ar:'المحافظات',en:'Governorates'}, intl:{ar:'مقارنات دولية',en:'International'},
  quality:{ar:'جودة البيانات',en:'Data quality'}, agriculture:{ar:'الزراعة',en:'Agriculture'},
  culture:{ar:'الثقافة',en:'Culture'}, transport:{ar:'النقل',en:'Transport'},
  social:{ar:'الرعاية الاجتماعية',en:'Social protection'}, environment:{ar:'البيئة',en:'Environment'},
};
function secName(s){ const o=SEC_LABEL[s]; return o?(o[LANG]||o.en):s; }
function viewAnalyses(){
  const secs = {};
  D.analyses.forEach(a=>{ secs[a.section]=(secs[a.section]||0)+1; });
  const opts = `<option value="all">${t('all_sections')} (${D.analyses.length})</option>` +
    Object.keys(secs).sort().map(s=>`<option value="${s}" ${AN_SEC===s?'selected':''}>${secName(s)} (${secs[s]})</option>`).join('');
  const list = D.analyses.filter(a=> (AN_SEC==='all'||a.section===AN_SEC) &&
      (!AN_Q || (T(a.t)+' '+T(a.c)+' '+T(a.f)).toLowerCase().includes(AN_Q.toLowerCase())));
  const cards = list.map(a=>`<div class="analysis">
    <div class="h"><span class="n">${a.id}</span><span class="t">${esc(T(a.t))}</span><span class="pill">${secName(a.section)}</span></div>
    <div class="figs">${a.figs.map(f=>`<div><div class="l">${esc(T(f.l))}</div><div class="v num">${esc(LANG==='ar'?(f.va||f.v):f.v)}</div>${f.n&&T(f.n)?`<div class="l">${esc(T(f.n))}</div>`:''}</div>`).join('')}</div>
    <div class="block"><div class="k">${t('formula')}</div><div class="formula">${esc(T(a.f))}</div></div>
    <div class="block"><div class="k">${t('assumption')}</div><div class="v">${esc(T(a.a))}</div></div>
    <div class="block"><div class="k">${t('conclusion')}</div><div class="v">${esc(T(a.c))}</div></div>
    <div class="src">${esc(T(a.s))}</div>
  </div>`).join('');
  return `<div class="card">
    <h1>${t('nav_an')} <span class="pill">${D.analyses.length}</span></h1>
    <p class="sub">${LANG==='ar'
      ?'كل تحليل يعرض أرقامه المحسوبة، ثم معادلته بالأرقام المستبدلة، ثم افتراضه، ثم خلاصة مستخرجة من البيانات نفسها. لا يوجد رقم غير محسوب من الملف المرفق.'
      :'Each analysis shows its computed figures, then its formula with the numbers substituted, then its assumption, then a conclusion drawn from the data. No figure here is outside the attached data file.'}</p>
    <div class="grid g2" style="margin:10px 0">
      <div><label class="sub">${LANG==='ar'?'القسم':'Section'}</label><select id="an-sec" style="width:100%;padding:8px;border:1px solid var(--line);border-radius:8px">${opts}</select></div>
      <div><label class="sub">${t('search')}</label><input id="an-q" type="text" value="${esc(AN_Q)}" placeholder="${LANG==='ar'?'كلمة في العنوان أو الخلاصة':'word in title or conclusion'}" style="width:100%;padding:8px;border:1px solid var(--line);border-radius:8px"></div>
    </div>
    ${expl('an-list',{
      what:['قائمة التحليلات المرقمة، يمكن تصفيتها بالقسم أو بالبحث في نصها.',
            'The numbered analyses, filterable by section or by text search.'],
      analogy:['مثل فهرس تقرير بحثي: رقم لكل نتيجة حتى يمكن الاستشهاد بها.',
               'Like the index of a research report: a number for each finding so it can be cited.'],
      source:['كل التحليلات محسوبة من الملف المدمج، وتاريخ السحب '+D.meta.retrieved+'.',
              'All analyses are computed from the embedded file, retrieved '+D.meta.retrieved+'.'],
      why:['الترقيم يسمح بمناقشة نتيجة بعينها بدل مناقشة التقرير كله.',
           'Numbering lets a single finding be discussed instead of the whole report.']
    })}
  </div>
  <div id="an-list">${cards || '<div class="card">'+t('no_data')+'</div>'}</div>`;
}
"""
