"""Exact high-lag obstructions for radial Wilson hops. Real coefficients."""
from collections import defaultdict
from itertools import product
import sympy as s
a=s.symbols('a0:5')
b=s.symbols('b0:5')
def dot(r,t):return sum(x*y for x,y in zip(r,t))
V=[(r,dot(r,r)//2) for r in product(range(-2,3),repeat=4)
    if dot(r,r) in (2,4,6,8)]
for w in [(1,0,0,0),(1,1,0,0)]:
    for n in range(1,5):
        S=[(r,i) for r,i in V if i<=n]
        H=max(dot(w,r) for r,i in S)
        eq=defaultdict(int)
        for r,i in S:
            for t,j in S:
                p=tuple(x+y for x,y in zip(r,t))
                if dot(w,p)>H:
                    eq[p]+=b[i]*b[j]-dot(r,t)*a[i]*a[j]
        eq={p:s.expand(v) for p,v in eq.items()}
        want=[b[n]**2-2*n*a[n]**2]
        if n<4:
            want+=[b[n]**2-[0,1,2,5][n]*a[n]**2]
        else:
            want+=[b[3]*b[4]-6*a[3]*a[4],
                   b[3]**2-6*a[3]**2+2*b[4]**2-8*a[4]**2,
                   b[3]**2+b[3]*b[4]-5*a[3]**2-4*a[3]*a[4]]
        print('normal',w,'shell',n,'height',H,'high lags',len(eq))
        for v in want:
            where=next(p for p,q in eq.items() if q in (v,2*v))
            print(where,'gives',v)
        # b_n²=2n a_n². For a nonzero last shell rescale a_n=1.
        polys=[v.subs(a[n],1) for v in want]
        assert list(s.groebner(polys,*sorted(set.union(*(v.free_symbols for v in polys)),key=str)))==[1]
print('unit ideal for every normalized top shell, both time classes')
