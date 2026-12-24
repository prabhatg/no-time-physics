"""Render conditional Gaussian fit and counterexample. No external assets."""
from math import cos,pi
import csv
with open('data.csv') as f:
    row=next(csv.DictReader(f))
y=float(row['contrast'])
s=float(row['sigma'])
ink='#18344d'
light='#dbe3ea'
teal='#00786b'
red='#aa461d'
slate='#526677'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="492" viewBox="0 0 1140 492">',
     '<rect width="1140" height="492" fill="#f8fafb"/>']
def text(x,y,msg,size=16,color=ink,bold=400):
    out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{bold}" font-family="DejaVu Sans">{msg}</text>')
def path(points,c,w=2):
    pts=' '.join('%.3f,%.3f'%(x,y) for x,y in points)
    out.append(f'<polyline points="{pts}" stroke="{c}" stroke-width="{w}" fill="none"/>')
text(34,41,'What can an observed 79% fringe tell us?',28,ink,700)
text(34,72,'Lithium-6   /   Two atoms in separate traps   /   Preiss et al., Figure 2',17,slate)
for x,t in [(34,'A   If the detector only reduces contrast'),(593,'B   If detection depends on relative phase')]:
    text(x,119,t,19,ink,700)
    for j in range(5):
        a=x+57+j*109
        path([(a,179),(a,352)],light,1)
        text(a-12,377,(['0','.25','.50','.75','1'] if x==34 else ['0','π/2','π','3π/2','2π'])[j],14,slate)
    path([(x+57,352),(x+493,352)],slate,1)
def X(v):return 91+436*v
text(78,155,'Two equally common labels',16,red,700)
path([(X(0),192),(X(.5),192)],red,9)
text(326,198,'maximum 0.50',15,red)
text(78,244,'Published fit',16,teal,700)
path([(X(y-s),238),(X(y+s),238)],teal,3)
for z in [y-s,y+s]:path([(X(z),229),(X(z),247)],teal)
out.append(f'<circle cx="{X(y)}" cy="238" r="5" fill="{teal}"/>')
text(361,271,'0.79 ± 0.02',15,teal)
text(78,308,'99% lower bound on p',16,ink,700)
path([(X(y-2.32635*s),303),(X(1),303)],ink,8)
text(389,331,'0.743',14,ink)
text(190,404,'Fractional contrast or p',15,slate)
text(625,155,'True 50%',15,red,700)
text(765,155,'After selection 79%',15,teal,700)
def Y(z):return 352-z*86.5
for j in [0,1,2]:
    text(625,Y(j)+5,str(j),14,slate)
    path([(650,Y(j)),(1086,Y(j))],light,1)
for k,c in [(.5,red),(y,teal)]:
    path([(650+x*436/200,Y(1-k*cos(2*pi*x/200))) for x in range(201)],c,3.5)
text(786,404,'Relative phase (rad)',15,slate)
text(34,448,'The curves in B are a counterexample. A phase-dependent detector can retain 80% overall and',17,ink)
text(34,474,'reproduce the fitted modulation. The curves are normalized to mean one and are not raw data.',17,ink)
open('contrast.svg','w').write('\n'.join(out+['</svg>'])+'\n')
