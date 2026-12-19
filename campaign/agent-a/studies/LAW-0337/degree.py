"""Post-score local rival and a histogram plus local-degree control."""
from collections import defaultdict,Counter
from itertools import permutations
from odds import shape,trees
from fractions import Fraction

for n in (6,8):
    D=defaultdict(Counter)
    target=(6,2,1,0,0) if n==6 else (9,2,1,0,0,0,0)
    sample={}
    for p in permutations(range(n)):
        if any(min(p[:i])==n-i for i in range(1,n)):continue
        h,E=shape(p)
        if sum(h)>14:continue
        u=[0]*n;v=u.copy()
        for a,b in E:
            u[a]+=1;v[b]+=1
        a=tuple(sorted(zip(u,v)))
        T=trees(n,E)
        D[h,a][T]+=1
        sample[h,a,T]=p
    for T in ([4,6] if n==6 else [12,27]):
        out=Counter()
        for (h,A),m in D.items():
            if h==target and T in m:out[sum((x+y)**2 for x,y in A)]+=m[T]
        print('n T Dcounts',n,T,sorted(out.items()))
    ratio,h,A=max((Fraction(max(m),min(m)),h,A) for (h,A),m in D.items())
    print('n ratio H ordered-degree-pairs(out,in)',n,ratio,h,A)
    for T,m in sorted(D[h,A].items()):
        print('T multiplicity representative',T,m,''.join(map(str,sample[h,A,T])))

# Post-score audit of an independent example and two extendible controls.
for p,q,t,u in [('50476213','46072513',16,23),('410352','315024',4,5),('56104732','52607413',12,21)]:
    def sig(w,m):
        n=len(w)
        z=list(range(n-1,n-1+m))+[int(a)+m*(int(a)==n-1) for a in w]
        h,E=shape(z)
        degrees=tuple(sorted((sum(i==x for i,j in E),sum(j==x for i,j in E)) for x in range(n+m)))
        return h,degrees
    assert sig(p,0)==sig(q,0)
    assert all(trees(len(w),shape(list(map(int,w)))[1])==k for w,k in [(p,t),(q,u)])
    if len(p)==8:
        h,A=sig(p,0)
        assert D[h,A][t]==D[h,A][u]==2
    if t!=16:
        for m in (1,2,80-len(p)):assert sig(p,m)==sig(q,m)
    print('verified local control',p,q,t,u)
