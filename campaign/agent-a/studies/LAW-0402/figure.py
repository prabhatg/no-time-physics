"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="457" viewBox="0 0 1160 457"><rect width="1160" height="457" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
import numpy as np
from scipy.special import ndtr
a=np.load('locked.npz')
z,zc,zs,zf,pc,ps,pf,cs,cf,lo,hi,power,pm=map(float,Path('score.log').read_text().splitlines()[1].split())
label(34,40,'The top mass leaves both dressing models in play',26,ink,700)
label(35,68,'LAW-0402    /    Retrospective ATLAS pole test    /    Conditional on hypercharge and bottom calibration',16,muted)
label(36,113,'Predictive density for a measured pole mass',18,ink,700)
label(740,113,'Evidence from one measurement',18,ink,700)
def px(v):return 62+(v-162)*18
def py(v):return 351-v*2070
for v in (0,.025,.05,.075,.10):
    line(62,py(v),674,py(v))
    label(54,py(v)+4,'%.3f'%v,12,muted,400,'end')
for x in range(164,197,4):
    label(px(x),374,str(x),13,muted,400,'middle')
for name,color in [('s',teal),('c',blue)]:
    masses=a[name][:,0]
    pts=[]
    for v in np.linspace(162,196,341):
        e=masses-v
        y=np.mean(np.exp(-.5*(e/np.where(e<0,1.70,1.52))**2))*np.sqrt(2/np.pi)/3.22
        pts.append('%.2f,%.2f'%(px(v),py(y)))
    s.append('<polyline fill="none" stroke="'+color+'" stroke-width="3.2" points="'+' '.join(pts)+'"/>')
line(px(172.79),141,px(172.79),351,red,2)
label(px(172.79)-8,160,'ATLAS 172.79',14,red,700,'end')
label(667,156,'per GeV',13,muted,400,'end')
label(368,399,'Pole mass (GeV)',14,muted,400,'middle')
for x,t,color in [(65,'Common',blue),(205,'Split',teal)]:
    line(x,428,x+26,428,color,4)
    label(x+34,433,t,15,color,700)
label(676,433,'95%% common range   %.2f – %.2f GeV'%(lo,hi),14,muted,400,'end')
for i,(name,value) in enumerate([('Common / split',cs),('Common / free shift',cf)]):
    y=158+54*i
    label(740,y,name,16,ink)
    label(1116,y,'%.2f ×'%value,21,blue,700,'end')
    line(740,y+15,1116,y+15)
label(740,260,'Neither ratio reaches the 10 × threshold.',15,muted)
label(740,318,'Power against a +0.070 log shift',17,ink,700)
line(740,348,1116,348,grid,10)
line(740,348,740+376*power,348,teal,10)
line(740+376*.9,336,740+376*.9,360,red,2)
label(740,381,'%.1f%% achieved'%(100*power),15,teal,700)
label(1116,381,'90% target',15,red,700,'end')
label(740,431,'The gravity calculation fails its own test.',15,ink,700)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
