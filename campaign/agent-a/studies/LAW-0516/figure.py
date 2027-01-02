"""Theoretical probabilities for two fixed donor pulses, no experimental points."""
from math import asin,sqrt,sin,pi,comb
T=asin(sqrt(.06))
q=[sin(T*sqrt(n))**2 for n in range(5)]
r=[.06*(sin(pi*sqrt(n+1))/sin(pi*sqrt(2)))**2 for n in range(5)]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="480" viewBox="0 0 960 480"><rect width="960" height="480" fill="#f7fafc"/><g font-family="Arial,sans-serif" fill="#203953">']
def text(x,y,t,f=15,c='#203953',a='start'):
    s.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}">{t}</text>')
def rect(x,y,w,h,c):
    s.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="2" fill="{c}"/>')
blue='#006f74'
orange='#b25121'
text(48,42,'Two donors agree for one photon. Three photons separate them.',27)
text(48,72,'Predicted probability that one pulse adds a photon, before detection losses',17)
for x,c,t in [(48,blue,'Number-selective exchange'),(336,orange,'Ordinary resonant pulse applied at random')]:
    rect(x,93,16,16,c)
    text(x+26,107,t)
for p in [0,5,10,15,20,25]:
    rect(85,380-p*9,835,1,'#c6d6df')
    text(70,385-p*9,f'{p}%',14,a='end')
for n in range(5):
    x=165+n*166
    text(x,407,str(n),17,a='middle')
    for u,pr,c in [(x-28,q[n],blue),(x+28,r[n],orange)]:
        rect(u-21,380-900*pr,42,900*pr,c)
        text(u,370-900*pr,('%.2f%%'%(100*pr)) if pr>1e-8 else '0%',14,c,'middle')
text(500,440,'Input photon number',16,a='middle')
text(48,465,'Both models have a dark vacuum. The ordinary pulse has an exact trapping state at three photons.',14)
print('\n'.join(s+['</g></svg>']),file=open('test.svg','w'))
