"""Rational feasibility bisection on symmetric block fluxes. Trial errors are budgets."""
from z3 import *
from fractions import Fraction as Q
from itertools import combinations
rank=[2,3,4,1]
edges=list(combinations(range(4),2))
nominal=[44,36,20,25,10,15]
a,b,c,d,e,f=q=Reals('a b c d e f')
def exists(mode,idx,mid,lower):
    s=Solver()
    for v in q:s.add(v>=0)
    for i,h in enumerate([100,79,76,45]):
        degree=Sum([v for v,pair in zip(q,edges) if i in pair])
        s.add(degree<=rank[i])
        if i==3 and not mode:continue
        slack=0 if mode<3 else 4*rank[i] # .004 per normalized return
        s.add(1000*degree>=10*h-slack,1000*degree<=10*h+slack)
    if mode>=2:
        for v,y in [(c,10),(e,5),(f,Q(15,2))]:
            if mode==2:s.add(100*v==2*y)
            else:s.add(48*v<=RealVal(str(y+Q(1,5))),52*v>=RealVal(str(y-Q(1,5))))
    if idx==3:num,den=b,a+b
    else:num,den=[c,e,f][idx],1
    t=RealVal(str(mid))*den
    s.add(num<=t if lower else num>=t)
    result=s.check()
    assert result in [sat,unsat]
    return result==sat
def end(mode,i,lower):
    l,r=Q(0),Q(1)
    assert exists(mode,i,1 if lower else 0,lower)
    for _ in range(30):
        m=(l+r)/2
        if exists(mode,i,m,lower)==lower:r=m
        else:l=m
    return float(l if lower else r)
for mode,name in enumerate(['three traces','four traces','known half','uncertain']):
    print(name,'hidden P,L,M and visible branch')
    for i in range(4):
        l,r=end(mode,i,True),end(mode,i,False)
        target=[.2,.1,.15,.45][i]
        assert l<=target<=r
        print('%.7f %.7f'%(l,r))
