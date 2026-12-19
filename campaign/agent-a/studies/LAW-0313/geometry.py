"""All planted permutations through six points, with every simple disjoint-arm cycle."""
from itertools import permutations,combinations
from math import factorial
from collections import Counter
def winding(poly,p):
    w=0;x,y=p
    for (i,j),(a,b) in zip(poly,poly[1:]+poly[:1]):
        s=(a-i)*(y-j)-(b-j)*(x-i)
        if not s and min(i,a)<=x<=max(i,a) and min(j,b)<=y<=max(j,b):raise ValueError('mark on boundary')
        if j<=y<b and s>0:w+=1
        if b<=y<j and s<0:w-=1
    return w
for n in range(7):
    counts=Counter()
    for p in permutations(range(1,n+1)):
        pts=list(enumerate((0,*p,n+1)))
        v=[y for x,y in pts]
        up=[[j for j in range(i+1,n+2) if v[i]<v[j] and
             not any(v[i]<k<v[j] for k in v[i+1:j])] for i in range(n+2)]
        def arms(i):
            if i==n+1:yield [i]
            for j in up[i]:
                for a in arms(j):yield [i]+a
        for a,b in combinations(arms(0),2):
            if set(a[1:-1])&set(b[1:-1]):continue
            path=a+b[-2:0:-1]
            poly=[pts[t] for t in path]
            counts['words']+=1
            for i in range(1,n+1):
                if i in path:continue
                k=winding(poly,pts[i])
                assert k==-winding([x[::-1] for x in poly],pts[i][::-1])
                counts[k]+=1
    print('n permutations words zero plus minus',n,factorial(n),counts['words'],counts[0],counts[1],counts[-1])
for p in [1,4]:
    for L in [2,4,6,8,10]:
        # Tangent is (p,1), perpendicular translation (-sqrt(p)*L,L/sqrt(p)).
        t=1 if p==1 else 2
        di,dj=-t*L,L//t
        assert t*dj==L and di+p*dj==0
        def counts(x,y):
            # Number of elementary intervals in the closed rectangle minus outer rank rows.
            N=(x+1)*(y+1)
            return N-(x+1)-(y+1)+1
        a=counts(p*10,10)
        b=counts(abs(di),dj)
        assert a==(t*10)**2 and b==L**2
        print('p L clockSquared rulerSquared nullHops',p,L,a,b,10*(p+1))
