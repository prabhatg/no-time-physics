"""Independent LAW-0407 check. Pure Python, rational D5 Freudenthal and Weyl.
No character table or source implementation is used. Integral weights only.
"""
from itertools import permutations, combinations, product
from functools import lru_cache
from fractions import Fraction as F
from math import prod

rho = (4, 3, 2, 1, 0)
roots = [tuple(int(n == i) + s*int(n == j) for n in range(5))
         for i,j in combinations(range(5), 2) for s in [+1, -1]]

def add(u,v,k=1):
    return tuple(a+k*b for a,b in zip(u,v))

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def norm(u):
    return dot(u,u)

def dom(x):
    v=sorted(map(abs,x),reverse=True)
    if prod(x)<0:
        v[4]*=-1
    return tuple(v)

def dim(lam):
    return prod(F(dot(add(lam,rho),r),dot(rho,r)) for r in roots)

def C2(lam):
    return F(2*dot(rho,lam)+norm(lam),2)

def test(lam, expected):
    @lru_cache(None)
    def m(u):
        if lam==u:
            return F(1)
        if norm(u)>norm(lam) or sum(lam)%2!=sum(u)%2:
            return 0
        den=2*(C2(lam)-C2(u))
        if den<=0:
            return 0
        val=F(0)
        for alpha in roots:
            # u is dominant, so norms increase along u+j alpha.
            v=add(u,alpha)
            while norm(v)<=norm(lam):
                val+=2*m(dom(v))*dot(v,alpha)
                v=add(v,alpha)
        val/=den
        assert val.denominator==1 and val>=0
        return val

    def singlet(start):
        # Multiply by the Weyl denominator of A2 x A1 and
        # extract a highest weight trivial on both simple factors.
        result=0
        for i,j,k in permutations((1,0,-1)):
            for t in [0,1]:
                v=add(start,(1-i,-j,-1-k,t,-t))
                sign=(i-j)*(i-k)*(j-k)//2*(-1)**t
                result+=sign*m(dom(v))
        return result
    # The convex hull of the Weyl orbit is inside this box.
    bounds=range(-max(lam),max(lam)+1)
    D=T=0
    for w in product(bounds, repeat=5):
        value=m(dom(w))
        D+=value
        T+=norm(w)*value
    T=F(T,10)
    assert D==dim(lam)
    assert T==dim(lam)*C2(lam)/45
    n=[singlet((i,i,i,-i,-i)) for i in range(-2,3)]
    assert n==expected
    print("highest",lam,"dim",D,"T",T,"zero multiplicity",m((0,)*5),
          "G6(1,1) singlets by a=-2,...,2",*n)

for k in range(1,6):
    v=tuple(F(10,k) if i<k else F(0) for i in range(5))
    print("vertex",k,"Weyl product",dim(v))
    assert dim(v)>5544 if k<5 else dim(v)==2772
test((2,)*5, [0,0,0,0,1])
test((1,)*5, [0,0,0,1,0])
test((1,1,0,0,0), [0,0,2,0,0])
