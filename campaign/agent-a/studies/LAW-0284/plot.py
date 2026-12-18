# Plot the exact congruence counts, plus the two-sign strict-separation test.
from pathlib import Path
import re
rows=[tuple(map(int,re.findall(r'\d+',r)[-3:])) for r in Path('modes.log').read_text().splitlines() if r.startswith('reflection')]
assert len(rows)==3
rows.append((3,3,0))
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 375" font-family="sans-serif" fill="#1f3249"><rect width="100%" height="100%" fill="#f8f9fb"/>')
def txt(x,y,s,sz=16,more=''):
    print(f'<text x="{x}" y="{y}" font-size="{sz}" {more}>{s}</text>')
txt(24,36,'Reflection tests for the composite metric',23,'font-weight="bold"')
txt(24,61,'Share of directions by sign. Numbers at right give exact counts.',15)
colors=['#23776c','#ba483a','#c0cbd7']
for i,name in enumerate(['Positive','Negative','Zero']):
    txt(284+125*i,92,name,15,'fill="'+colors[i]+'" font-weight="bold"' if i!=2 else '')
txt(670,92,'+   /   −   /   0',16)
for i,(name,r) in enumerate(zip(['4 old sites · diagonal','8 old sites · diagonal','8 old sites · axis','Separated · six products'],rows)):
    x=275
    y=107+i*53
    txt(24,y+21,name)
    for v,c in zip(r,colors):
        w=360*v/sum(r)
        print(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="30" fill="{c}"/>')
        x+=w
    txt(670,y+21,'  /  '.join(map(str,r)),17)
txt(24,334,'Top three rows use the k² coefficient and touch a boundary or seam.',15)
txt(24,356,'Only the last row uses strictly separated supports, at k = 0 and even side N ≥ 4.',15)
print('</svg>')
