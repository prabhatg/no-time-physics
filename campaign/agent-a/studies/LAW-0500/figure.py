ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="484" font-family="DejaVu Sans,sans-serif"><title>Clock ratios and three-photon interference</title><rect width="1120" height="484" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import cos,pi
label(32,39,'A   Optical clock rate agreement',23,ink,b=700)
label(32,67,'European network • cycle residual / standard error',15,gray)
label(585,39,'B   Three-photon coincidence rates',23,ink,b=700)
label(585,67,'Menssen et al. • sixfold rate (mHz), rescaled by pair data',15,gray)
line(553,24,553,460)
X=lambda x:300+63*x
for x in range(-3,4):
    line(X(x),93,X(x),380,ink if x==0 else grid)
    label(X(x),404,str(x),14,gray,'middle')
for x in (-3.144,3.144):line(X(x),93,X(x),380,red,1.5)
for i,row in enumerate(open('ratecheck.log').readlines()[2:12]):
    name,_,_,v,*_=row.split();v=float(v);y=110+28*i
    label(32,y+5,name,15)
    line(X(v-1),y,X(v+1),y,teal,2)
    dot(X(v),y,teal,5)
label(32,440,'Bars show ±1 standard error. Red lines mark ±3.144.',15)
label(32,463,'Ten triangles share six independent cycle coordinates.',14,gray)
U=lambda x:637+213*x
V=lambda y:380-18*(y-14)
for y in range(14,31,4):
    line(637,V(y),1063,V(y))
    label(625,V(y)+5,str(y),14,gray,'end')
for x in (0,.5,1,1.5,2):label(U(x),404,str(x)+'π' if x else '0',14,gray,'middle')
rows=[list(map(float,r.split())) for r in open('triadcheck.log').readlines()[4:11]]
p,q,r=[rows[i][-1] for i in (0,3,6)]
line(637,V((p+q+r)/3),1063,V((p+q+r)/3),red,2)
curve([(U(t/100),V(q+((p+r)/2-q)*(1+cos(pi*t/100))/2)) for t in range(201)],teal)
for x,_,_,_,y in rows:dot(U(x),V(y),ink,5)
label(585,440,'Setting in radians. Endpoint fits use 0, π and 2π.',15)
label(585,463,'Constant in red, attenuated cosine in green. Digitized data.',14,gray)
open('test.svg','w').write('\n'.join(z+['</svg>','']))
