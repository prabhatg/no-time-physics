"""Separate charge-resolved benchmark. No calibration data or predictor imports."""
from math import cos,sin,sqrt
from cmath import exp
from collections import defaultdict
from itertools import product

def direct(i,mode,k,l):
    alpha,tilt,v,phi=(490+61*i)/1000,(630+47*i)/1000,(770+59*i)/1000,(-1)**i*(260+93*i)/1000
    # Compress the fixed planar direction to one basis axis. Third is the recoil mode.
    w=(cos(alpha),-sin(alpha)*cos(tilt),-sin(alpha)*sin(tilt))
    twist={'fourth':-1,'pump':-1,'weak':exp(.0009j)}.get(mode,1)
    d=(cos(v),sin(v)*cos(tilt),sin(v)*sin(tilt)*twist)
    phase=exp(1j*phi)*(-1 if mode=='scalar' else 1)
    source=defaultdict(float)
    for x,y in product(range(2),repeat=2):
        source[6-x-y,3+x+y-k-l,(x+y)%2]+=(-1)**((1-k)*x+(1-l)*y)/4
    weight=sum(a*a for a in source.values())
    scan=[]
    for z in (1,1j,-1,-1j):
        out=defaultdict(complex)
        for (a,b,p),amp in source.items():
            for j,record in enumerate((w,d)):
                incident=b+2*j
                for click in range(1+(incident>=2)):
                    A,B=a-2*j,incident-2*click
                    assert 0<=A<=9 and 0<=B<=9 and A+B+k+l+2*click==9
                    for idx,val in enumerate(record):
                        c=amp*val*(z*phase*(2*click-1))**j
                        out[click,A,B,p,idx]+=c/(sqrt(2) if incident<2 else 2)
        scan.append([sum(abs(v)**2 for key,v in out.items() if key[0]==bit)/weight for bit in [0,1]])
    return weight,scan
