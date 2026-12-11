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
text(30,44,'Three dials each move 1,200 extra marks',30,ink,1)
text(30,80,'Each bar locates 3,600 units of extra work across three supplies.',20,grey)
cols=[teal,'#4766a0',rust]
for i,t in enumerate(['Auxiliary U','Spare V','Outside Z']):
    text(232+i*198,125,t,18,cols[i],1)
rows={r['mode']:r for r in csv.DictReader(open('forecast.csv')) if int(r['j'])==1200}
for i,(m,title) in enumerate(zip(['bare','split','inside','outside','bias'],['No refill','Half refill','Full refill','External refill','Phase bias'])):
    y=149+51*i
    text(30,y+22,title)
    x=232
    box(x,y,590,'#e5edf0')
    for j,k in enumerate('UVZ'):
        deficit=[10000,8000,8000][j]-int(rows[m][k])
        w=590*deficit//3600
        if w:
            box(x,y,w,cols[j])
            text(x+12,y+22,k+'    '+format(deficit,','),17,'white',1)
        x+=w
    if m=='bias':
        text(x+12,y+22,'No additional work',17,ink,1)
text(30,432,'An outside refill conceals the shift from both internal meters.',19,ink,1)
text(30,457,'A change of phase at fixed work conceals it from all three.',18,grey)
Path('comparison.svg').write_text('\n'.join(out+['</g></svg>'])+'\n')
