# CODE-GUIDE — how the IDSC app is built

## Layout of the source
```
raw/            fetch scripts that talk to IDSC
  intl.py           international indicators, paginated from the GIS service
  download.py       governorate sector tables
  series.py         indicator values from the kms API, one file per indicator
  prepare_national.py  raw API rows  -> data/national.json (series by frequency)
  prepare_gov.py    raw sector tables -> data/gov_long.json (+ data/excluded.json)
build/
  names_gov.py      Arabic -> English names for governorate indicators and sectors
  build_snapshot.py everything -> snapshot.json (one object embedded in the page)
  analyses1.py      56 analyses: trend, range position, volatility (national series)
  analyses2.py      11 analyses: cross-indicator ratios (credit/deposits, cover, debt…)
  analyses3.py      15 analyses: governorate concentration, per-capita, change
  analyses4.py      15 analyses: international ranks + data-quality checks
  analyses5.py      19 analyses: growth, per-capita depth, coverage breadth, exclusions
  app_css.py        the stylesheet
  app_js1.py        i18n, helpers, SVG chart engine, shell, overview screen
  app_js2.py        series screen, comparison screen (governorates and international)
  app_js3.py        simulations, analyses screen
  app_js4.py        sources screen, event wiring, boot
  build_app.py      concatenates everything into app/index.html
  selftest.py       615 automated UI checks in headless Chrome
  verify.py         32 independent recomputations compared with the rendered page
  shots.py          real screenshots of each screen
```

## The data object (`DATA` inside index.html)
```
DATA.meta        source URLs, API path, retrieval date
DATA.national[]  {id, ar, en, src_ar, src_en, dims, from, to, series{monthly|annual|…: [{d,v,u,ua,lab,laba}]}}
DATA.gov[]       {s, sar, sen, i, ien, g, y, v}   one row per indicator-governorate-year
DATA.govpop{}    {governorate: {year: population}}   from the governorate master table
DATA.intl{}      {indicators[], meta{}, rows[[indicator, category, country, value, rank, countries, sector]]}
DATA.excluded{}  indicators dropped for publishing two values per governorate-year
DATA.analyses[]  {id, section, t{ar,en}, figs[], f{ar,en}, a{ar,en}, c{ar,en}, s{ar,en}, va per figure}
DATA.licence     IDSC usage policy, verbatim Arabic
```

## Rendering model
- `render()` redraws the whole page from `SCREEN` plus a handful of module variables (`SEL_NAT`, `SEL_PER`, `CMP_MODE`, `CMP_IND`, `CMP_YEAR`, `CMP_PC`, `CMP_INTL`, `AN_SEC`, `AN_Q`).
- `setLang(l)` writes the language to `localStorage` (`idsc.lang`), flips `dir` on `<html>` and re-renders. That is the whole i18n mechanism: every visible string is `{ar, en}` and read through `t()` for interface text or `T()` for data text.
- Simulations are the exception: they do not re-render, they recompute into `#out-<id>` on every `input` event so the cursor never jumps.

## Charts
`svgLine(series, opts)` and `svgBars(items, opts)` build SVG strings: scales, four gridlines, axis labels, one `<path>` per series, optional dots. The y-axis drops to zero only when the minimum is below 35% of the maximum, so a slow series is not flattened into a straight line.

## Analyses
Each analysis is produced by a Python function that reads the snapshot, computes every figure, and composes four fields: the figures, the formula with the numbers substituted, the assumption, and a conclusion that states direction and magnitude. Nothing is written by hand into the HTML; the page only formats what `analyses*.json` contains.

## Verification
`selftest.py` injects a script into a copy of the page, walks the entire state space (50 indicators × their frequencies, every governorate indicator × year, every international index, all 116 analyses, both languages, every simulation), collects `window.onerror`, `unhandledrejection` and `console.error`, and fails on any `undefined`/`NaN` in visible text.
`verify.py` recomputes 32 figures straight from `raw/` downloads with its own arithmetic, then compares them with the numbers the browser printed, matched by indicator and frequency.

## Rebuilding
```
cd raw    && python3 prepare_national.py && python3 prepare_gov.py
cd ../build && python3 build_snapshot.py
python3 analyses1.py && python3 analyses2.py && python3 analyses3.py && python3 analyses4.py && python3 analyses5.py
python3 build_app.py && python3 selftest.py && python3 verify.py && python3 shots.py
```
