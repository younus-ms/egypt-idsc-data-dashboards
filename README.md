# لوحات مؤشرات مصر (IDSC) — Egypt IDSC data dashboards

**أسئلة يجيبها:** أي المؤشرات توقفت عن التحديث؟ وأين تختلف الأرقام عن المصدر الأصلي؟
**Questions it answers:** Which indicators stopped updating, and where do the figures disagree with the original source?

> **البيانات غير مضمّنة في هذا المستودع** — ترخيص المصدر لا يسمح بإعادة توزيع البيانات. الكود وسكربتات البناء والتحليلات موجودة كاملة، وطريقة تنزيل البيانات من المصدر مشروحة في قسم تحديث البيانات أدناه.
> **The data is not included in this repository** — the source licence does not permit redistribution. The code, build scripts and analyses are complete; how to fetch the data yourself is described in the data-refresh section below.


![لقطة من البرنامج / Screenshot](shots/01_overview_ar.png)


**العربية** | [English below](#english)

تطبيق واحد يعمل بلا إنترنت (ملف HTML يُفتح بالنقر المزدوج) لبيانات مركز المعلومات ودعم اتخاذ القرار بمجلس الوزراء المصري: 50 مؤشرًا وطنيًا بسلاسلها الزمنية، ومؤشرات 27 محافظة، و106 مؤشرات دولية، مع **116 تحليلًا مرقّمًا** وست محاكاات.

## ما يحتويه المجلد
| الملف | الوصف |
|---|---|
| `index.html` | التطبيق الكامل (يعمل بلا شبكة، لا مكتبات خارجية، رسوم SVG مكتوبة يدويًا) |
| `source.zip` | الكود المصدري كاملًا: سكربتات السحب والبناء والتحقق والبيانات الخام |
| `README.md` | هذا الملف (عربي + إنجليزي) |
| `LOG.md` | سجل العمل: ما تم، وما فشل، وما عولج |
| `CODE-GUIDE.md` | شرح كل جزء من الكود |
| `screenshots/` | صور حقيقية من التطبيق أثناء تشغيله |

## كيف تستخدمه
1. نزّل `index.html` وافتحه بالنقر المزدوج (Chrome أو Edge أو Firefox).
2. التنقل بين الشاشات من الشريط العلوي: نظرة عامة، السلاسل الزمنية، المقارنة، المحاكاة، التحليلات المرقمة، المصادر والمنهج.
3. زر العربية/English في الأعلى يغيّر اللغة كاملة (RTL/LTR)، والاختيار يُحفظ كافتراضي في المتصفح.
4. كل شاشة وكل رسم وكل جدول وكل تحكم تحته «شرح مبسط / Plain explanation» قابل للفتح: ما يقيسه، تشبيه يومي، مصدر الأرقام، ولماذا يهم.

## المصادر
- صفحة اللوحات: https://idsc.gov.eg/dashboard
- قاعدة المؤشرات: `POST https://idsc.gov.eg/kms/api/IDSCIntegration/GetIndicatorsIDSC` و`GetDatasetValuesWithPaginationIDSC`
- خدمة GIS الرسمية: `https://www.egis.idsc.gov.eg/server/rest/services/…/FeatureServer/0/query`
- تاريخ السحب: **2026-12-26**

## الترخيص
المحتوى مملوك لمركز المعلومات ودعم اتخاذ القرار ومتاح — حسب سياسة الاستخدام المنشورة على https://idsc.gov.eg/terms-of-use/11 — للاستخدام الشخصي غير التجاري فقط، ويُحظر إعادة النشر أو التوزيع أو التعديل أو البيع دون إذن كتابي مسبق من المركز. التطبيق أداة شخصية/تعليمية ولا يجوز إعادة توزيعه تجاريًا.

## حدود يجب معرفتها
- واجهة المؤشرات تعيد الإجمالي الوطني فقط، فالتفصيل المحافظي جاء من جداول GIS الرسمية.
- خدمة مؤشرات الصحة للمحافظات فارغة على خادم المركز (صفر صفوف).
- المؤشرات الدولية لقطة واحدة لكل مؤشر، ليست سلسلة زمنية.
- تسعة مؤشرات محافظية استُبعدت لأن المصدر ينشر لها قيمتين مختلفتين لنفس المحافظة والسنة بلا تمييز.

---

## English

A single offline file (double-click to open) for Egypt's Information and Decision Support Center (IDSC) data: 50 national indicators with their time series, indicators for all 27 governorates, 106 international indices, **116 numbered analyses** and six simulations.

### Contents
| File | What it is |
|---|---|
| `index.html` | The whole app: offline, no external libraries, hand-written SVG charts |
| `source.zip` | Full source: fetch, build, verification scripts and the raw downloads |
| `README.md` | This file (Arabic + English) |
| `LOG.md` | Work log: what was done, what failed, what was fixed |
| `CODE-GUIDE.md` | A walk through every part of the code |
| `screenshots/` | Real screenshots of the running app |

### How to use it
1. Download `index.html` and double-click it (Chrome, Edge or Firefox).
2. Move between screens from the top bar: overview, series, comparison, simulation, numbered analyses, sources and method.
3. The العربية/English button switches the whole interface (RTL/LTR) and remembers the choice as the default.
4. Every screen, chart, table and control carries a collapsible "شرح مبسط / Plain explanation": what it measures, an everyday analogy, where the numbers come from, and why it matters.

### Sources
- Dashboards page: https://idsc.gov.eg/dashboard
- Indicator API: `POST https://idsc.gov.eg/kms/api/IDSCIntegration/GetIndicatorsIDSC` and `GetDatasetValuesWithPaginationIDSC`
- Official GIS service: `https://www.egis.idsc.gov.eg/server/rest/services/…/FeatureServer/0/query`
- Retrieved: **2026-12-26**

### Licence
All content belongs to IDSC and, under its published usage policy (https://idsc.gov.eg/terms-of-use/11), is provided for informational and educational use only and may be viewed, downloaded and printed for personal, non-commercial use. Redistribution, modification, publication or sale requires IDSC's prior written permission. This app is a personal/educational tool and must not be redistributed commercially.

### Known limits
- The indicator API returns national totals only; governorate detail comes from the official GIS tables.
- The health governorate service is empty on IDSC's server (zero rows).
- International indices are a single observation each, not time series.
- Nine governorate indicators were excluded because the source publishes two different values for the same governorate-year with no label telling them apart.

## لينكس / Linux

```bash
bash run.sh
```

البيانات غير مضمّنة هنا، فالسكربت يتأكد من بايثون ويترجم سكربتات البناء ويطبع أمر البناء `python3 build/app_css.py` بعد تنزيل البيانات من المصدر.

```bash
bash run.sh
```

The data is not included, so the script checks python3, compiles the build scripts and prints the build command `python3 build/app_css.py` to run after fetching the data from the source.
