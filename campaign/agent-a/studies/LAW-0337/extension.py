"""Check analytic all-size extension on representative cases."""
from induce import records
from odds import shape
def lift(p,m):
    return list(range(len(p)-1,len(p)-1+m))+[z if z<len(p)-1 else z+m for z in p]
for p,q in [([0,2,5,4,1,3],[1,3,4,0,5,2]),([1,5,6,7,0,4,3,2],[5,1,7,3,4,0,6,2])]:
    for n in [len(p),10,30,50,80]:
        P,Q=[lift(a,n-len(a)) for a in (p,q)]
        hp,ep=shape(P);hq,eq=shape(Q)
        assert hp==hq
        e,c,T=records(P)[2:5];f,d,U=records(Q)[2:5]
        assert c==d==1 and e==f and (T,U)==((4,6) if len(p)==6 else (12,27))
        print('n b T U',n,e-n+1,T,U)
