from pathlib import Path
import math
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" font-family="DejaVu Sans, sans-serif"><rect width="100%" height="100%" fill="#f8fafc"/>']
ink='#152c44'
grey='#53687c'
red='#b03731'
teal='#00786d'
def txt(x,y,s,n=15,color=ink,w=400,anchor='start'):
    S.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{color}" font-weight="{w}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c='#ccd7df',k=1):
    S.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{k}"/>')
import re
txt(32,37,'A static clock cannot identify gravity',25,ink,700)
txt(32,66,'Exterior diamond at radius 3  •  fractional change of the fourth root of volume per unit GM',16,grey)
data=[l.split() for l in Path('gravcheck.log').read_text().splitlines() if re.match('^3 (0|0.5) (-1|1) ',l)]
line(194,106,194,325,ink)
for i in range(7):
    xx=194+114*i
    txt(xx,100,'0' if i==0 else f'−{i/10:.1f}',14,grey,400,'middle')
    if i:line(xx,108,xx,325)
for j,name in enumerate(['At rest','Moving at 0.5 c']):
    txt(24,166+118*j,name,17,ink,600)
for i,row in enumerate(data):
    w=round(-1140*float(row[5]),3)
    y=125+(i//2)*118+(i%2)*42
    c=[teal,red][i%2]
    S.append(f'<rect x="195" y="{y}" width="{w}" height="30" fill="{c}"/>')
    txt(205,y+21,['GR','Fixed cone'][i%2],15,'white',700)
    txt(205+w,y+21,f'−{abs(float(row[5])):.5f}',15,c,700)
txt(30,369,'The two models coincide at rest. Tilting the same experiment splits their predictions by 40%.',18,ink,600)
txt(30,402,'Analytic weak-field comparison with fixed coordinate endpoints. No experimental data are plotted.',15,grey)
S.append('</svg>')
Path('work.svg').write_text(''.join(S))
