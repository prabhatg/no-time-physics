from pathlib import Path
import csv
ink='#122e42'
teal='#007773'
rust='#ad492c'
grey='#496476'
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 470" width="940" height="470"><rect width="940" height="470" fill="#f7fafb"/><g font-family="DejaVu Sans, sans-serif">']
def text(x,y,t,size=18,color=ink,bold=0):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}">{t}</text>')
def box(x,y,w,c):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="3" fill="{c}"/>')
from collections import Counter
with open('scores.csv') as f:
    pairs=Counter((round(float(r['phaseA'])*6),round(float(r['phaseB'])*6)) for r in csv.DictReader(f) if r['mode']=='private' and r['v']=='1')
text(32,47,'Only one phase pairing agrees',31,ink,1)
text(32,81,'120 independent histories   /   clear local references   /   tolerance 0.01 turn',18,grey)
text(34,131,'Clock A',17,ink,1)
for j,label in enumerate(['B = 0','B = ⅓ turn','B = ⅔ turn']):
    text(220+j*237,131,label,18,ink,1)
for i,label in enumerate(['0','½ turn']):
    y=148+i*85
    text(35,y+42,label,21)
    for j in range(3):
        x=170+237*j
        color=teal if i==j==0 else '#dce6ee'
        out.append(f'<rect x="{x}" y="{y}" width="224" height="72" rx="6" fill="{color}"/>')
        text(x+22,y+44,str(pairs[3*i,2*j])+(' match' if i==j==0 else ' differ'),23,'white' if i==j==0 else ink,1)
text(33,353,'Hold A fixed. Swap the final two contacts at B.',22,ink,1)
text(33,393,'XXZZZX   →   0 turns',20,teal,1)
text(459,393,'XXZZXZ   →   ⅓ turn',20,rust,1)
text(33,436,'Both mechanisms return to their starting states and use the same energy as before.',18,grey)
Path('comparison.svg').write_text('\n'.join(out+['</g></svg>'])+'\n')
