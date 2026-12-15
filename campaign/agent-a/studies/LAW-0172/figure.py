"""Two order measurements with explicit failures. Draw a deterministic SVG."""
import numpy as np
from pathlib import Path
D=np.loadtxt('diamond.dat',skiprows=1)
C=np.loadtxt('chain/data.txt')
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 495" font-family="sans-serif"><rect width="100%" height="100%" fill="#f7f7f2"/>']
fg,red,blue,grey='#192e43','#ac4525','#006d77','#d4dbdb'
def t(x,y,label,size=15,col=fg,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{col}">{label}</text>')
def l(x,y,X,Y,col=grey,w=1):
    out.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{col}" stroke-width="{w}"/>')
t(35,41,'One order, two measurements',27)
t(35,72,'Clock scatter grows with duration. Averaging spatial estimates reduces error but can lose readings.',18)
t(50,118,'Clock scatter in edges',20)
t(565,118,'Spatial RMS error at outer duration 16',20)
x=lambda r:90+(r-10)*12
y=lambda s:348-(s-.7)*335
for h in [.7,.9,1.1,1.3]:
    l(82,y(h),466,y(h));t(70,y(h)+5,h,14,fg,'end')
points=[]
for age in np.unique(C[:,0]):
    h=np.std(C[C[:,0]==age,3],ddof=1)
    points.append((x(age),y(h)))
    t(x(age),374,int(age),14,fg,'middle')
    out.append(f'<circle cx="{x(age)}" cy="{y(h)}" r="5" fill="{blue}"/>')
for a,b in zip(points,points[1:]):l(*a,*b,blue,2)
t(265,405,'Tip separation / ℓ',16,fg,'middle')
for i,d in enumerate([3,5,7]):
    q=D[(D[:,0]==16)&(D[:,2]==d)]
    X=620+i*153
    for j,k in enumerate([5,8,11]):
        r=q[q[:,k]>0,k]*16/d-1
        err=(r@r/len(r))**.5
        h=err*860
        c=[red,blue,fg][j]
        l(X+30*j,348,X+30*j,348-h,c,21)
        t(X+30*j,338-h,f'{100*err:.1f}',12,c,'middle')
    t(X+30,376,f'{d} ℓ',15,fg,'middle')
    t(X+30,399,'missing 0 / 7 / 0' if d==7 else 'all 48 returned',13,fg,'middle')
for j,(label,c) in enumerate([('Min',red),('2-link',blue),('Thick',fg)]):t(622+140*j,149,label+' (%)',14,c)
t(42,448,'1,728 independent diamonds for the clock. Spatial errors are conditional on a returned value.',16)
t(42,473,'Each group of spatial trials shares its background across target separations. Finite sizes only.',15)
Path('order.svg').write_text('\n'.join(out+['</svg>'])+'\n')
