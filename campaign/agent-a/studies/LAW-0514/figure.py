ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="570" font-family="DejaVu Sans,sans-serif"><title>Supernova residuals and fitted gain coefficients under different assumptions.</title><rect width="1120" height="570" fill="#f9fbfa"/>']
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
import json
data=json.loads(Path('reduced.json').read_text())
b=data['bins']
y,t,V=[np.array(b[k]) for k in ['residual','template','cov']]
a=np.linalg.solve(V,np.ones(len(y)))
a/=a.sum()
label(32,42,'A photon gain large enough to matter would tilt the Hubble diagram',25,b=700)
label(32,74,'Pantheon+    /    1,125 light curves    /    1,063 supernova IDs    /    absolute brightness removed',16,gray)
line(644,99,644,534)
label(32,121,'Brightness residual  (mag)',19,b=700)
label(672,121,'Fitted gain coefficient',19,b=700)
X=lambda x:78+525*x/.46
Y=lambda y:310-700*y
for i in range(-2,3):
    line(78,Y(.1*i),602,Y(.1*i),grid,1 if i else 2)
    label(68,Y(.1*i)+5,'%.1f'%(i/10),14,gray,'end')
for i in range(5):
    label(X(i/10),480,'%.1f'%(i/10),14,gray,'middle')
label(338,509,'Redshift',15,gray,'middle')
curve([(X(i/1000),Y(-2.5*log10(1+i/1000)-a@t)) for i in range(23,451)],red)
line(X(.023),Y(0),X(.45),Y(0),teal,3)
for x,v,s in zip(b['z'],y-a@y,np.sqrt(np.diag(V))):
    line(X(x),Y(v-s),X(x),Y(v+s),ink,2)
    dot(X(x),Y(v),ink,4)
line(61,538,88,538,teal,3)
label(96,543,'Transparent',14)
line(215,538,242,538,red,3)
label(250,543,'Unit gain',14)
dot(365,538,ink,4)
label(380,543,'17 bins ± 1 marginal SE',14)
R=lambda x:808+195*x
for x in (0,1):
    for j in range(4):line(R(x),194+78*j,R(x),230+78*j,teal if not x else red,2)
    label(R(x),151,['0  transparent','1  required'][x],14,teal if not x else red,'middle')
for i,(key,txt) in enumerate([('primary','Primary fit'),('per-survey','Survey offsets'),('to-0.15','Through z = 0.15'),('evolution-z','Free linear drift')]):
    _,_,A,B,C=data['contrasts'][key]
    g,s=B/C,1/C**.5
    k=188+78*i
    label(672,k,txt,15,b=700)
    label(1091,k,'%.3f ± %.3f'%(g,s),15,gray,'end')
    line(R(g-s),k+21,R(g+s),k+21,ink,3)
    dot(R(g),k+21,ink,6)
label(672,503,'A redshift trend in intrinsic brightness can',16,gray)
label(672,527,'mask the gain. Intervals show one SE.',16,gray)
Path('test.svg').write_text('\n'.join(z+['</svg>'])+'\n')
