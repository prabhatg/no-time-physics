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
from bulk import limit
txt(30,40,'Does applying the equation recover the source?',26,ink,700)
txt(30,73,'Residual as a percentage of the unit source. A true inverse gives zero.',17,grey)
txt(36,118,'Background',16,ink,700)
txt(250,118,'Homogeneous drive',16,teal,700)
txt(497,118,'Spatial wave',16,red,700)
X=lambda x:round(615+122*x,2)
for v in [-3,-2,-1,0,1,2]:
    line(X(v),142,X(v),372,grey if v==0 else '#d1dde3',2 if v==0 else 1)
    txt(X(v),396,str(v)+'%',14,grey,400,'middle')
for i,name in enumerate(['Flat','de Sitter','Radiation','Negative curvature']):
    y=166+i*58
    txt(36,y+6,name,16,ink,500)
    for j,case in enumerate([(6,0),(8,4)]):
        v=round(100*(limit(i,*case)[1]-1),3)
        c=teal if j==0 else red
        pos=y+(j-.5)*20
        line(X(0),pos,X(v),pos,c,10)
        S.append(f'<circle cx="{X(v)}" cy="{pos}" r="5" fill="{c}"/>')
        txt(X(v)+(10 if v>=0 else -10),pos+5,("%.3f"%v)+'%',14,c,700,'start' if v>=0 else 'end')
txt(30,427,'LAW-0363   /   Sequential continuum limits. Radiation and flat space both have R = 0.',14,grey)
Path('inverse.svg').write_text(chr(10).join(S+['</svg>'])+chr(10))
