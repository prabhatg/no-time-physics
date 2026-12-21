"""Uniform r in (0,1), so u has density 2/u³. Test at s=15."""
from mixture import R,densities
# tails from cuts.log are <7e-6 in both lists beyond t=512.
s=R(15)
area=[R(0),R(0)]
for j in range(15,512):
    n=64 if j<100 else 8
    for i in range(n):
        x=R(j)+R(i).union(R(i+1))/n
        area=[a+2*s*r/(n*x*x) for a,r in zip(area,densities(x))]
for i,a in enumerate(area):
    v=a+R(0,(2*s*R('7e-6')/512**2).upper())
    print('uniform thinning s=15',i,'%.9f %.9f'%(float(v.lower()),float(v.upper())))
    assert v<0
from cuts import A,B,forward,fmt
pairs=[[],[]]
for band,l in [(A,1),(B,15)]:
    area=[R(0),R(0)]
    for j in range(l,512):
        n=64 if j<100 else 8
        for i in range(n):
            x=R(j)+R(i).union(R(i+1))/n
            area=[a+r/(n*x*x) for a,r in zip(area,densities(x))]
    for k,v in enumerate(densities(band)):
        pairs[k].append(2*band*(area[k]-R(0).union(R('.01'))*v/band**2+R(0,R('7e-6')/512**2)))
for k,pair in enumerate(pairs):
    print('uniform thinning',k,'A B',*(fmt(v) for v in pair),'AA AB total',*(fmt(v) for v in forward(pair)))
