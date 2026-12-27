"""Independent sector score via the spectral formula for a 2x2 squared block."""
from math import pi,cos,sin,hypot,sqrt,comb
from itertools import product
import csv
from fractions import Fraction as Q

def far(g,t,sgn):
    a,b,c,d=g
    c*=sgn
    u,v,h=a*a+b*b,c*c+d*d,a*c+b*d
    r=hypot(u-v,2*h)
    if not r: return 0.
    l1=(u+v+r)/2
    l2=(a*d-b*c)**2/l1
    return (h*(cos(t*sqrt(l1))-cos(t*sqrt(l2)))/r)**2
def score(g,t,idx):
    p,q=far(g,t,idx),far(g,t,-idx)
    return p,(p+q)/2
with open('chips.csv') as f:
    rows=list(csv.reader(f))[1:]
for label,*magnitudes in rows:
    g=tuple(map(float,magnitudes))
    idx=1 if label=='zero' else -1
    t=2*pi/sum(g)
    a,b=score(g,t,idx)
    print(label,'one swap ns %.6f actual %.9f tagged %.9f'%(1000/sum(g),a,b))
    stress=[score([x+y for x,y in zip(g,eps)],t*j/1000,idx)
            for eps in product([-.003,.003],repeat=4) for j in range(950,1051)]
    for series in zip(*stress):
        print('timing and coupling grid %.7f to %.7f'%(min(series),max(series)))
    print('tag, 10 percent loss, -0.03 bias, grid minimum %.6f'%(min(p[1] for p in stress)*.9-.03))
    if idx==-1:
        print('minimum tag overlap at .05 ceiling %.7f'%((b-.05)/(b-a)))
        print('at 90 percent survival and -.03 bias %.7f'%((b-.08/.9)/(b-a)))
    # Calibration multiplicative only, hypothetical transfer. Both tag sectors
    # use the same chip couplings. No raw likelihood for corrected populations.
s,quoted=.976,.015
for p in [s,s-quoted,s-2*quoted]:
    print('photonic %.3f min coherence %.3f max marker D %.7f required selection ratio %.4f'%(
        p,2*p-1,sqrt(1-(2*p-1)**2),p/(1-p)))
def tail(n,t,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(t,n+1))
for n,t,null,alts in [(256,206,Q(3,4),[Q(17,20),Q(9,10),Q(1)]),
                      (128,76,Q(1,2),[Q(3,4),Q(17,20),Q(19,20)])]:
    assert tail(n,t,null)<=Q(1,40)<tail(n,t-1,null)
    for p in [null]+alts:
        v=tail(n,t,p)
        print(n,t,p,'pass %.10g miss %.10g'%(float(v),float(1-v)))
