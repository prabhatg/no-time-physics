"""Deterministic plot of the exact-energy comparison and charge budget."""
from pathlib import Path
from campaign import dual,one
from scipy.stats import binom
from math import log10
from functools import lru_cache
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="615" viewBox="0 0 1080 615">',
     '<rect width="1080" height="615" fill="#f7f9fa"/>']
ink='#142f44'; dim='#3b5569';blue='#066d87';red='#b14419';green='#086552'
def text(x,y,s,size=16,col=ink,bold=False,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{s}</text>')
def line(x,y,X,Y,c='#c8d4dc',w=1):
    out.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def point(x,y,c):out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
def X(e):return round(90+535*(log10(e)+5)/2,2)
def Y(q):return round(462-3100*(q-.02),2)
text(36,48,'How source memory changes a five-station test',29,ink,True)
text(36,80,'False rejection under flat-space locality for 17 or more perfect rounds out of 24',18,dim)
text(40,125,'False-positive rate',17,ink,True)
for i in (2,4,5,6,8,10,12):
    y=Y(i/100)
    line(90,y,625,y,green if i==5 else '#d4dfe6',2 if i==5 else 1)
    text(75,y+5,str(i)+'%',15,green if i==5 else dim,i==5,'end')
for e,label in [(1e-5,'0.001%'),(1e-4,'0.01%'),(1e-3,'0.1%')]:
    x=X(e)
    line(x,152,x,462,'#d4dfe6')
    text(x,488,label,16,dim,False,'middle')
def curve(points,col):
    out.append('<path d="M'+' L'.join(str(X(x))+' '+str(Y(y)) for x,y in points)+'" fill="none" stroke="'+col+'" stroke-width="3.4"/>')
a=[]
for i in range(205):
    _,y,x,_=dual(14*(1.6/14)**(i/204))
    if 1e-5<=x<=1e-3:a.append((x,y))
curve(a,red)
curve([(10**(-5+i/100),binom.sf(16,24,one(10**(-5+i/100)))) for i in range(201)],blue)
for p,c in [(.05060431831,red),(.039629559,blue)]:point(X(.0001),Y(p),c)
text(355,525,'Mean excitation per late endpoint',17,ink,True,'middle')
line(664,120,664,520)
text(693,151,'At 0.01% excitation',21,ink,True)
for i,(p,c,s) in enumerate([('5.06%',red,'Adaptive source'),('3.96%',blue,'Stationary source')]):
    y=203+i*53
    text(693,y,p,24,c,True);text(797,y,s,16,c,True)
line(693,302,735,302,green,2)
text(749,307,'5% decision limit',16,green,True)
text(693,360,'With a trusted energy check',19,ink,True)
text(693,404,'4.28%',24,green,True)
text(798,404,'Worst case',17,ink,True)
text(693,440,'5% signals, 95% audits.',16,dim)
text(693,468,'Abort on any failed audit.',16,dim)
text(693,496,'No average energy promise needed.',16,dim)
line(35,555,1045,555)
text(36,588,'Model calculations. Both curves assume a trusted bit measurement. The audit also requires independent settings.',15,dim)
Path('memory.svg').write_text('\n'.join(out+['</svg>','']))
