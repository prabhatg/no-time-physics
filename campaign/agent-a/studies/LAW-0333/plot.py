from pathlib import Path
import numpy as np
from scipy.stats import t
a=np.loadtxt('profiles.dat')
m=np.loadtxt('mass.dat')
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 375" font-family="sans-serif" fill="#182d45"><rect width="940" height="375" fill="#fafbfd"/>']
def label(x,y,text,size=14,extra=''):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" {extra}>{text}</text>')
def line(x,y,w,v,c,other=''):
    s.append(f'<path d="M{x} {y}L{w} {v}" stroke="{c}" stroke-width="2" {other}/>')
label(25,32,'Does a fourth field follow the first three?',19,'font-weight="bold"')
label(512,32,'Does the massive signal see the shape?',19,'font-weight="bold"')
label(25,57,'Local cubic error   ·   1,024 inner events   ·   z = 1')
label(512,57,'Normalized transmission at μ = 1   ·   paired orders')
for j in range(5):
    x=120+90*j
    line(x,95,x,273,'#e1e7ec')
    label(x-12,295,f'{.2*j:.1f}')
for i,(sh,name,y) in enumerate([(0,'Full',139),(1,'Restricted',218)]):
    b=a[(a[:,0]==1024)&(a[:,2]==3)&(a[:,3]==1)&(a[:,4]==sh)&(a[:,5]==0),32]
    x=120+b.mean()*450; e=t.ppf(.975,7)*b.std(ddof=1)/np.sqrt(8)*450
    label(24,y+4,name)
    color=['#a23f28','#006965'][i]
    line(x-e,y,x+e,y,color)
    s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>')
    label(x-22,y-15,f'{b.mean():.3f}')
line(232.5,95,232.5,273,'#687783','stroke-dasharray="5 5"')
label(197,86,'Gate 0.25',13)
for j in range(5):
    v=.18+.02*j;y=270-(v-.18)*2100
    label(514,y+4,f'{v:.2f}')
    line(562,y,901,y,'#e1e7ec')
for j in range(8):
    b=m[(m[:,0]==1024)&(m[:,1]==j),6]
    u,v=270-(b[2]-.18)*2100,270-(b[1]-.18)*2100
    x=611+8*j
    line(x,u,x+175,v,'#93acbc')
    for h,k,c in [(x,u,'#006965'),(x+175,v,'#a23f28')]:
        s.append(f'<circle cx="{h}" cy="{k}" r="3.4" fill="{c}"/>')
label(580,295,'Spatial weight')
label(760,295,'Temporal weight')
label(25,334,'Mean and 95% Student intervals across 8 hosts.')
label(512,334,'All 8 paired differences are positive.')
label(25,358,'Both means exceed the transfer threshold.')
label(512,358,'Density tracking eliminates the split by construction.')
Path('test.svg').write_text('\n'.join(s+['</svg>','']))
