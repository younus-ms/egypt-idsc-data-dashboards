import io, re

# 1) exclude the ambiguous indicator in prepare_gov
p = '.'
s = open(p, encoding='utf-8').read()
marker = "        if not ind or not gov or v is None or not y:\n            continue"
add = marker + "\n        if ind == 'عدد مراكز الشباب':\n            continue  # two different values per governorate-year in the source"
if 'عدد مراكز الشباب' not in s:
    s = s.replace(marker, add)
    open(p, 'w', encoding='utf-8').write(s)
    print('prepare_gov patched')

# 2) swap youth centres for sports clubs in analyses3
p3 = '.'
s3 = open(p3, encoding='utf-8').read()
n = s3.count('عدد مراكز الشباب')
s3 = s3.replace('عدد مراكز الشباب', 'عدد الأندية الرياضية')
open(p3, 'w', encoding='utf-8').write(s3)
print('analyses3 replaced', n)

# 3) add two more per-capita indicators in analyses5
p5 = '.'
s5 = open(p5, encoding='utf-8').read()
old = "          ('عدد دور السينما', 'cinemas')]"
new = "          ('عدد دور السينما', 'cinemas'), ('عدد الملاعب الرياضية', 'sports fields'), ('عدد الصالات المغطاة', 'indoor halls')]"
if old in s5 and 'sports fields' not in s5:
    s5 = s5.replace(old, new)
    open(p5, 'w', encoding='utf-8').write(s5)
    print('analyses5 extended')
