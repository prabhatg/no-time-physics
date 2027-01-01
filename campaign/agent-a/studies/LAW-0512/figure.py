ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>Circulation in an ideal three-port model and a measured ring.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import log10
from pathlib import Path
import numpy as np
label(31,42,'When the three port pairs disagree',27,b=700)
label(31,74,'A lossless three-port device requires the same signed power difference on every pair.',17,gray)
line(550,101,550,451)
label(31,126,'Ideal matched loop',21,b=700)
label(31,153,'Predicted difference, all three pairs',15,teal)
label(585,126,'Passive superconducting ring',21,b=700)
label(585,153,'Digitized power differences at two selected peaks',15,gray)
x=lambda e:292+108*e
y=lambda d:378-181*d
for i in range(5):
    u=i/4
    line(76,y(u),508,y(u))
    label(65,y(u)+5,'%g'%u,14,gray,'end')
    label(x(i-2),402,str(i-2),14,gray,'middle')
curve([(x(t),y(16/(16+12*t*t-3*t**4+t**6))) for t in [i/100 for i in range(-200,201)]],teal)
label(292,433,'Detuning / port half-width',15,ink,'middle')
v=lambda d:718+1000*d
for i in range(4):
    line(v(.1*i),197,v(.1*i),377,grid if i else gray)
    label(v(.1*i),402,'%g'%(.1*i),14,gray,'middle')
for j in range(3):
    label(584,232+63*j,['Pair 12','Pair 23','Pair 31'][j],15)
raw=np.loadtxt('pixels.csv',delimiter=',').reshape(2,46,3,3)
for k,(i,c) in enumerate([(24,teal),(43,red)]):
    a=np.median(raw[k,i-1:i+2],axis=0)
    if k:a=a.T
    for j in range(3):
        p,q=a[j,(j+1)%3],a[(j+1)%3,j]
        d=(p*p-q*q)/108**2
        lo=(max(0,p-3)/109)**2-((q+3)/107)**2
        hi=((p+3)/107)**2-(max(0,q-3)/109)**2
        h=218+63*j+k*19
        line(v(lo),h,v(hi),h,c,3)
        dot(v(d),h,c,5)
    dot(691+k*195,427,c,5)
    label(704+k*195,433,['A  6.538 GHz','B  6.583 GHz'][k],15,c)
label(31,475,'Each setting uses its own forward direction. Bars show ±3 pixel sensitivity. Source: Navarathna et al., Fig. 9.',14,gray)
z.append('</svg>')
Path('test.svg').write_text('\n'.join(z)+'\n')
