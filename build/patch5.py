p = '.'
s = open(p, encoding='utf-8').read()

# LPI percentile from Egypt's own row
s = s.replace("""    n_lp = max(r['NoOfCountries'] for r in lp)
    egy_lp = [r for r in lp if r.get('CountryName_E') == 'Egypt']
    if egy_lp:
        checks.append(('intl_egy_lpi_percentile', (n_lp - egy_lp[0]['Rank'] + 1) / n_lp * 100, 0.01))""",
"""    egy_lp = [r for r in lp if r.get('CountryName_E') == 'Egypt']
    if egy_lp:
        n_lp = egy_lp[0]['NoOfCountries']
        checks.append(('intl_egy_lpi_percentile', (n_lp - egy_lp[0]['Rank'] + 1) / n_lp * 100, 0.01))""")

# drop illiteracy checks (those indicators are excluded from the app)
s = s.replace("""fem = [v for g, y, v in gov_rows('معدل الامية-اناث') if y == 2019]
checks.append(('gov_illit_female_mean_2019', statistics.mean(fem), 0.05))""", "")
s = s.replace("""male = {(g, y): v for g, y, v in gov_rows('معدل الامية-ذكور')}
female = {(g, y): v for g, y, v in gov_rows('معدل الامية-اناث')}
common_years = sorted({y for (_, y) in male} & {y for (_, y) in female})
yy = common_years[-1] if common_years else None
gaps = [female[(g, yy)] - male[(g, yy)] for (g, y) in female if y == yy and (g, yy) in male]
checks.append(('illit_gap_mean', statistics.mean(gaps), 0.05))
print('illiteracy gap year', yy, 'governorates', len(gaps))""",
"""# second governorate check: number of museums per governorate-year coverage
muse = dedupe([(g, y, v) for g, y, v in gov_rows('عدد المتاحف') if y == max(yy for _, yy, _ in gov_rows('عدد المتاحف'))])
checks.append(('gov_museums_total', sum(v for _, _, v in muse), 0.01))""")
s = s.replace("""    if label.startswith('an_') or label.startswith('pop_gini') or label.startswith('illit') or label == 'reserve_cover_months':""",
"""    if label.startswith('an_') or label.startswith('pop_gini') or label == 'reserve_cover_months':""")
open(p, 'w', encoding='utf-8').write(s)
print('verify patched')
