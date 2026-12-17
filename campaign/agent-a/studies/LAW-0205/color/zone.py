"""64 momenta. Exact isolating intervals, listed as p/pi*2 and ticks 1e-8."""
import sympy as s
from itertools import product
from functools import lru_cache
from math import isqrt
t=s.symbols('t')
M=10**8
def roots(poly):
    ints=s.Poly(poly,t).intervals(eps=s.Rational(1,M*M*100))
    ans=[]
    for (l,u),n in ints:
        assert l>=0
        a=isqrt(int(M*M*l)); b=1+isqrt(int(M*M*u))
        assert b-a<=2
        ans.extend([(a,b)]*n)
    return ans
@lru_cache(None)
def branch(z,k):
    r=t-z
    poly=16*r**3-48*r**2+24*r-k
    ans=roots(poly)
    assert len(ans)==3
    assert all(x>M//6 or (x==0 and z==k==0) for x,_ in ans)
    return ans
# Full h, energies ± singular values of W+iK. Work over
# Q(i,sqrt(3)). Positive squares via Newton recurrence on 6 eigenvalues.
I=s.I
om=(-1+I*s.sqrt(3))/2
C=s.diag(1,om,om.conjugate())
S=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
eye=s.eye
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
def free(p):
    U=[I**m*L for m,L in zip(p,[C,S,eye(3)])]
    W=sum((eye(3)-(L+L.H)/2 for L in U),s.zeros(3))
    K=sum((s.kronecker_product(A,(L-L.H)/(2*I)) for A,L in zip(pauli,U)),s.zeros(6))
    D=s.kronecker_product(eye(2),W)+I*K
    B=(D.H*D).expand()
    # Independently compare actual K to the reduced formula on this grid.
    G=(K*K).expand()
    r=G-(p[2]%2)*eye(6)
    k=p[0]%2+p[1]%2
    assert ((16*r-48*eye(6))*r*r+24*r-k*eye(6)).expand()==s.zeros(6)
    assert (6-K.trace())==6 and G.trace().expand()==6+6*(p[2]%2)
    A=eye(6)
    f=1
    for n in range(1,7):
        T=(B*A).expand()
        e=(-T.trace()/n).expand()
        f=t*f+e
        A=T+e*eye(6)
    assert A.expand()==s.zeros(6)
    assert f.is_rational_function(t)
    assert all(c.is_Rational for c in s.Poly(f,t).all_coeffs())
    a=roots(f)
    assert len(a)==6 and all(16*l>3*M for l,_ in a)
    return a
print('px py pz   K (three positive or zero branches in tick pairs)   h_free (six positive in tick pairs)')
nz=0
for p in product(range(4),repeat=3):
    a=branch(p[2]%2,p[0]%2+p[1]%2)
    if a[0][0]==0: nz+=1
    out=free(p)
    print(*p,*[u for pair in a+out for u in pair])
assert nz==8
