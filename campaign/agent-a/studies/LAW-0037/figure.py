"""Direct contrast of matched and randomized private memories."""
import csv
rows=list(csv.DictReader(open('controls.csv')))
def dark(prep,i):
    r,=[r for r in rows if r['law']=='binary' and r['preparation']==prep and int(r['link'])==i]
    return float(r['dark'])
out=['''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="390" viewBox="0 0 880 390">
<title>Matched memories hide a failure that independent preparations reveal</title>
<rect width="880" height="390" fill="#f7fafc"/>
<g fill="#183042" font-family="DejaVu Sans,sans-serif">
<text x="32" y="44" font-size="24" font-weight="bold">Identical preparation can conceal disagreement</text>
<text x="32" y="75" font-size="16">Binary memory model · dark-port probability · zero indicates agreement</text>
<text x="32" y="119" font-size="16">Local comparison</text>
<text x="272" y="119" font-size="16">Matched</text>
<text x="415" y="119" font-size="16">Independent preparations</text>''']
for k,label in enumerate(['n,r ↔ 0,u','n,u ↔ 0,v','t,r ↔ 0,v','t,0 ↔ 0,d','p,r ↔ 0,d','B gap vs doubled A']):
    i=k+1 if k<5 else 8
    y=157+39*k
    d=dark('independent',i)
    out.append(f'<g font-size="17"><text x="32" y="{y}">{label}</text><text x="280" y="{y}">{dark("matched",i):.4f}</text><rect x="415" y="{y-13}" width="335" height="12" fill="#dce6ea"/><rect x="415" y="{y-13}" width="{d*335}" height="12" fill="#00796e"/><text x="764" y="{y}">{d:.4f}</text></g>')
open('memory.svg','w').write('\n'.join(out)+'\n</g></svg>\n')
