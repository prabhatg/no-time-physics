"""Comparison of quantities with different limits. Data only from the archive."""
from pathlib import Path
import numpy as np
from scipy.stats import t
items=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 450" width="1080" height="450" font-family="Arial,sans-serif"><rect width="1080" height="450" fill="#f6f8f9"/>']
blue='#006d78';red='#b83d20';gray='#526272';ink='#102b3c'
def text(x,y,s,c=ink,size=15,bold=400,align='start'):
    items.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{bold}" text-anchor="{align}">{s}</text>')
def line(x,y,X,Y,c=gray,w=1,d=''):
    items.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}" {d}/>')
def dot(x,y,c):
    items.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
text(26,35,'LAW-0335     /     Three tests of a common scale',ink,23,700)
for i,(a,b) in enumerate([('A    Geometric shear','Coefficient in a unit slab'),('B    Change of entropy slope','Complex field    Δ(ηℓ²) × 1,000'),('C    Clock transfer','Fourth-probe error (%)')]):
    x=i*350+20
    items.append(f'<rect x="{x}" y="56" rx="9" width="340" height="342" fill="#ffffff"/>')
    text(x+14,86,a,ink,19,700)
    text(x+14,110,b,gray)
def bg(x,f,levels,target):
    for u in levels:
        y=f(u)
        line(x,y,x+260,y,'#d7e2e6')
        text(x-10,y+5,str(u),gray,14,400,'end')
    line(x,f(target),x+260,f(target),red,2,'stroke-dasharray="5 4"')
def ci(x,y,q):
    z=t.ppf(.975,len(q)-1)*np.std(q,ddof=1)/np.sqrt(len(q))
    lo,hi=y(q.mean()-z),y(q.mean()+z)
    line(x,lo,x,hi,blue,2)
    for j in [lo,hi]:line(x-6,j,x+6,j,blue,2)
    dot(x,y(q.mean()),blue)
    return y(q.mean())
f=lambda u:260-u*114
bg(75,f,[-.5,0,.5,1],1)
g=np.loadtxt('geometric.log',skiprows=3,max_rows=6)
for j,(r,v,_) in enumerate(g):
    x=80+50*j
    if j:line(x-50,f(g[j-1,1]),x,f(v),blue,2)
    dot(x,f(v),blue);text(x,341,['1/16','1','16','256','4k','65k'][j],gray,13,400,'middle')
text(77,370,'Density ρ',ink,14,600)
text(320,370,'Einstein = 1',red,14,600,'end')
f=lambda u:268-14*u
pred=float(Path('shift.log').read_text().splitlines()[0].split()[-1])*1000
bg(425,f,[-3,0,3,6,9],pred)
a,b=[np.loadtxt(j+'.dat') for j in ['ar','response']]
for i in range(4):
    c=i%2;s=i//2*3
    u,v=[x[x[:,2]==c].reshape(8,6,8)[:,s:s+3] for x in [a,b]]
    q=u[0,:,5];w=(q-q.mean())/sum((q-q.mean())**2)
    ci(455+i*65,f,2000*(v[:,:,7]-u[:,:,7])@w)
    text(455+i*65,341,['A','B'][c],blue,14,700,'middle')
text(488,359,'Small',gray,13,400,'middle');text(618,359,'Larger',gray,13,400,'middle')
text(555,383,'Continuum forecast  −2.67',red,14,600,'middle')
f=lambda u:321-u*4.5
bg(775,f,[0,10,20,30,40],25)
z=np.loadtxt('uv.dat')
for i,n in enumerate([500,1000,2000]):
    x=802+i*100
    y=ci(x,f,z[(z[:,2]==1)&(z[:,1]==n),36]*100)
    if i:line(x-100,old,x,y,blue,2)
    old=y;text(x,342,n,gray,14,400,'middle')
text(775,371,'Interior events',ink,14,600);text(1031,371,'Gate 25%',red,14,600,'end')
text(28,429,'Bars show nominal 95% Student intervals over eight paired orders (B) or three nested families (C). Panel A uses quadrature.',gray,15)
Path('results.svg').write_text('\n'.join(items+['</svg>','']))
