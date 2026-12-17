from math import gcd, isqrt
from sympy import symbols, Matrix, simplify, totient
import z3
# Integral W tests. Entries are transverse to the fixed ambient hyperbolic plane.
N={}
for k in range(1,161):
    def good(u,v):
        L=u*u+v*v-k*k
        return L%(2*k)==0 and gcd(k,u,v,L//(2*k))==1
    n=sum(good(u,v) for u in range(2*k) for v in range(2*k))
    N[k]=n
    if k==isqrt(k)**2:
        t=isqrt(k)
        assert good(t,t if t%2==0 else 0)
    seen=set()
    for a in range(1,isqrt(k)+1):
        b=isqrt(k-a*a)
        if b*b+a*a==k and k%2 and gcd(a,b)==1:
            hits={(j*a%(2*k),j*b%(2*k)) for j in range(1,2*k,2) if gcd(j,k)==1}
            assert len(hits)==totient(k) and all(good(*w) for w in hits)
            assert len(hits)<=n
            assert hits.isdisjoint(seen)
            seen.update(hits)
assert N[1]==2
print('Primitive residues and disjointness through k=160 verified. N(1..12)',*[N[k] for k in range(1,13)])
a,b,c,d,k,m,r=symbols('a b c d k m r',positive=True)
A=2*r*r/(a*c)
B=2*k*r*r/(b*d)
C=2*m*r*r/(a*d)
J=Matrix([A,B,C]).jacobian([c,d,b]).det()
assert simplify(J- A*B*C/(b*c*d))==0
print('Scaled shape Jacobian',J)
# Negative-control obstruction with unit products and a finite gate.
a,b,c,d,A,B=z3.Reals('a b c d A B')
S=z3.Solver()
for h in (a,b,c,d): S.add(h>=1,h<=2)
S.add(A>=1,A<=1.1,B>=5,B<=6,A*a*c==B*b*d)
assert S.check()==z3.unsat
print('Both turns unit at incompatible finite ratio',S.check())
u,v,t,k=z3.Ints('u v t k')
S=z3.Solver()
S.add(u*u+v*v==2*k*t+k*k,z3.Or((t+k)**2-t*t-u*u-v*v!=0,t-(t+k)!=-k))
assert S.check()==z3.unsat
print('Non-null or wrong transverse pairing',S.check())
