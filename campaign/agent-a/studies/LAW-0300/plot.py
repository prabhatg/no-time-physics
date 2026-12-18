"""Outward gap intervals. Dependency-free SVG for the research index."""
import math,re
from pathlib import Path
boxes={}
for f in ['ring','neutral']:
    for row in Path(f+'.log').read_text().splitlines():
        if row.startswith('2 u '):
            boxes[2,row.split()[2]]=[int(i)*1e-12 for i in row.split()[-2:]]
        elif row.startswith('V u '):
            boxes[int(row.split()[2]),row.split()[3]]=[int(i)*1e-20 for i in re.findall(r'\d+',row)[-4:-2]]
a=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="435" viewBox="0 0 900 435"><rect width="900" height="435" fill="#fafbfc"/><g font-family="sans-serif" fill="#1a3347">']
def label(x,y,t,size=15,anc='start',fill='#1a3347'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anc}" fill="{fill}">{t}</text>')
def line(x,y,x1,y1,c,w=1):
    a.append(f'<path d="M{x},{y} L{x1},{y1}" stroke="{c}" stroke-width="{w}"/>')
def loc(l):return round(193+54*(15+math.log10(l)),2)
label(24,35,'First excitation after removing the exact target zero modes',23)
label(24,65,'Intervals bound the interacting energy gap in hopping units. The boxes have different shapes.')
for j in range(-15,-2,2):
    x=loc(10**j)
    line(x,102,x,367,'#d5dee6')
    label(x,95,'10'+str(j).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹')),14,'middle')
for k,V in enumerate([2,4,8]):
    y=140+90*k
    col='#19618b' if V==2 else '#a14524'
    label(24,y,str(V)+' sites',17)
    label(24,y+22,'Charged' if V==2 else 'Neutral',14,fill=col)
    for i,u in enumerate(['1/4','1']):
        Y=y-8+30*i
        label(110,Y+5,'u = '+u,14)
        l,r=map(loc,boxes[V,u])
        line(l,Y,r,Y,col,6)
        for x in [l,r]:line(x,Y-7,x,Y+7,col,2)
        x=loc(V**-15/(4 if i==0 else 1))
        line(x,Y-10,x,Y+10,'#131c23',2)
    line(20,y+41,874,y+41,'#d5dee6')
label(24,395,'Black marks show the first-order matrix element u V⁻¹⁵. Narrow bounds can appear as one stroke.')
label(24,418,'The calculation gives no asymptotic exponent for the interacting gap.',14)
print(''.join(a)+'</g></svg>')
