"""Dimensionless integrated half-curvature and independent record comparisons."""
from math import pi,sqrt,fsum
import numpy as np
D=sqrt(6)/4
c=sqrt(6)/(2*pi)
U=.3440434108371
A=[1/D]
for n in range(1,64):
    A.append(-fsum(A[n-i]*((i==1)+c*(-1)**(i+1)*U**i/i) for i in range(1,n+1))/D)
def score(line,r):
    assert len(line)<=len(A)
    return 3/r**2*fsum(t*a/(2*pi*sqrt(6)*r*r)**i for i,(t,a) in enumerate(zip(line,A)))
for m in [128,512,2048]:
    data=[list(map(int,row.split())) for row in open('paths%d.txt'%m)]
    signed=[list(map(int,row.split())) for row in open('signed%d.txt'%m)]
    assert len(data)==len(signed)==256 and all(d[7]==z[0] for d,z in zip(data,signed))
    target=sqrt(24*pi*m)
    print(m,'joint %.5f'%target)
    for name,ls in [('link',[x[7:] for x in data]),('signed',signed)]:
        for r in [1.375,1.5,4]:
            s=np.array([score(row,r) for row in ls])
            b=s.mean()
            sig=s.std(ddof=1)
            print(name,r,'mean SD joint-ratio min max count_in_band pass',' '.join('%.6f'%x for x in [b,sig,b/target,s.min(),s.max()]),sum(abs(s/target-1)<=.2),bool(sig<b and abs(b/target-1)<=.2))
    obs=np.array([x[:8] for x in data])
    for j,n,p in [(0,7,1),(3,6,.5)]:
        for desc,k,l in [('clock',0,1),('left',1,2),('right',2,2)]:
            x=obs[:,j+k]
            # calibrated by known intensity; report missing records explicitly
            estimate=(x/(m*p))**.25
            print(desc,p,'empty mean sd',sum(x==0),'%.6f %.6f'%(estimate.mean(),estimate.std(ddof=1)))
        print('spatial correlation %.6f'%np.corrcoef(obs[:,j+1],obs[:,j+2])[0,1])
    print('clock calibration held, raw thinned/full means %.6f'%((obs[:,3]**.25).mean()/(obs[:,0]**.25).mean()))
