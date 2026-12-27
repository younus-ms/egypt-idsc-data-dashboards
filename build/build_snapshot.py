import json, os, sys
sys.path.insert(0, ".")
from names_gov import GOV_EN, SECTOR_EN, SECTOR_AR

D = "."
OUT = "."
os.makedirs(OUT, exist_ok=True)

nat = json.load(open(os.path.join(D, "national.json")))
gov = json.load(open(os.path.join(D, "gov_long.json")))
for r in gov:
    r["ien"] = GOV_EN.get(r["i"], r["i"])
    r["sar"] = SECTOR_AR.get(r["s"], r["s"])
    r["sen"] = SECTOR_EN.get(r["s"], r["s"])

master = json.load(open(os.path.join(D, "gov_master.json")))
pop = {}
for r in master:
    g = r.get("GOV_NAME"); y = r.get("YEAR"); p = r.get("POPULATION")
    if g and y and p:
        pop.setdefault(g, {})[int(y)] = p

intl = json.load(open(os.path.join(D, "international.json")))
KEEP = {"Egypt", "Saudi Arabia", "Morocco", "Jordan", "Turkiye", "Turkey", "South Africa",
        "Algeria", "Tunisia", "Libya", "United Arab Emirates", "Qatar", "Kuwait", "Iraq",
        "Lebanon", "Sudan", "Israel", "Greece", "Italy", "Spain", "Malaysia", "Indonesia",
        "Nigeria", "Kenya", "Ethiopia", "India", "China", "United States", "Germany",
        "United Kingdom", "France", "Brazil", "Mexico", "Poland", "Vietnam", "Philippines",
        "Pakistan", "Bangladesh", "Thailand", "Chile", "Colombia", "Peru", "Argentina"}
rows = []
for r in intl:
    c = r.get("CountryName_E")
    v = r.get("Value")
    if not c or v is None:
        continue
    rows.append([r.get("IndicatorName_E"), r.get("CategoryName_E"), c, v,
                 r.get("Rank"), r.get("NoOfCountries"), r.get("SectorName_E")])
inds = sorted({r[0] for r in rows if r[0]})
cat = {}
for r in rows:
    if r[0]:
        cat[r[0]] = [r[1], r[6]]

try:
    excluded = json.load(open(os.path.join(D, "excluded.json")))
except Exception:
    excluded = {"ambiguous": {}, "rate_above_100": []}

snap = {
    "meta": {
        "source": "IDSC - Information and Decision Support Center, Egyptian Cabinet",
        "source_url": "https://idsc.gov.eg/dashboard",
        "indicators_url": "https://idsc.gov.eg/indicators",
        "gis_url": "https://www.egis.idsc.gov.eg/server/rest/services",
        "api": "/kms/api/IDSCIntegration",
        "retrieved": "2026-12-26",
    },
    "national": nat,
    "gov": gov,
    "govpop": pop,
    "intl": {"indicators": inds, "meta": cat, "rows": rows},
    "excluded": excluded,
}
json.dump(snap, open(os.path.join(OUT, "snapshot.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print("snapshot bytes", os.path.getsize(os.path.join(OUT, "snapshot.json")))
print("national", len(nat), "gov rows", len(gov), "govs", len(pop), "intl rows", len(rows), "intl indicators", len(inds))
