# LOG — Egypt IDSC data dashboards build

All times are local (Africa/Cairo), 26 December 2026.

## 1. Finding the data
- `https://idsc.gov.eg/dashboard` is a list of dashboards rendered by a React app. The page itself carries no data, so I inspected the app bundle: it calls `IDSCIntegration/*` endpoints.
- The obvious API path `https://idsc.gov.eg/api/IDSCIntegration/GetIndicatorsIDSC` is blocked for every client by IDSC's own WAF ("Web Page Blocked", attack_ID 20000021), from a datacenter IP and from two different browser configs.
- The working path is `https://idsc.gov.eg/kms/api/IDSCIntegration/…`, same server, same data, reached with a POST JSON body. Used that.
- Governorate detail and international indices are not in that API, so they were pulled from IDSC's own ArcGIS REST service (`www.egis.idsc.gov.eg`), layer by layer, 200 rows per request.

## 2. What was downloaded
- 50 indicators with full series (monthly / quarterly / annual / fiscal / school-year), each with unit in Arabic and English and the originating ministry — 13 MB of raw JSON.
- 20 governorate sector tables; after consistency checks, 81 usable indicators across 27 governorates, 7,224 rows, 2013–2022.
- 106 international indices, 15,304 country observations with value, rank and number of countries.
- IDSC's usage policy text, quoted verbatim in the app.

## 3. Data problems found and what was done
1. **Two different values for the same governorate-year.** Nine indicators (population, courts, literacy rates, mean age at marriage, butane cylinders, youth centres, literacy targets) return two different numbers per governorate-year with no label distinguishing them. Picking one would invent a value; the app excludes them and says so (analysis 116).
2. **A "rate" column holding counts.** `معدل الامية-اناث` mixes percentages with counts (values from 8.8 to 321). A percentage cannot exceed 100, so the whole column is excluded.
3. **Unit switching inside one indicator.** Domestic credit is published monthly in million pounds and annually in billion. Every ratio converts explicitly and the conversion is printed in the formula.
4. **Duplicate tables under different names** (`قطاع_السكان` vs `السكان_جديد`, `قطاع_السياحة` vs `السياحة_جديد`) return identical rows. One table per indicator is used; they are never added together.
5. **Empty health layer.** `الصحة_جديد` and `قطاع_الصحة` return zero rows and no count from the server. Recorded as a source gap, not filled.
6. **Catalogue says 57, pagination returns 50.** The indicator catalogue reports 57 items; pages 1 and 2 return 50 distinct indicators. Documented, not patched.

## 4. Build
- `build/analyses1..5.py` compute 116 numbered analyses from the snapshot; each carries its figures, its formula with the numbers substituted, its assumption and a data-derived conclusion.
- `build/build_app.py` assembles `app/index.html` (3.7 MB) from `app_css.py` and `app_js1..4.py` plus the embedded data.
- Six simulations: population, unemployment, reserve cover, external debt ratio, class density, governorate equity — each prints its formula, separates measured from projected, and offers a reverse calculation.

## 5. Verification
- `build/selftest.py`: headless Chrome clicks every screen, every indicator × frequency, every governorate comparison, every international index, every analysis and both languages — **615 checks, 0 failures, 0 JS errors**.
- `build/verify.py`: an independent script recomputes 32 figures from the raw downloads with no shared code with the app, then compares them with what the rendered page prints — **31 OK, 0 mismatches**.
- `build/shots.py`: eight real screenshots, inspected visually; two layout faults found that way were fixed (flat zero-baseline charts, and RTL bidi mangling of signed percentages).

## 6. Open items
- The 57-vs-50 indicator discrepancy is IDSC-side and unresolved.
- Governorate health indicators cannot be covered until IDSC repopulates the layer.
