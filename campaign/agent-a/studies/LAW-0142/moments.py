"""Scalar moments from LAW-0141 heat.py. No spin or vertex functions."""
import sympy as S
from functools import lru_cache
from collections import defaultdict
a,b,c,U,e,y=S.symbols('a b c U e y')
# analytic dimension d=4-2e. Strip Gamma(e)^2. Keep two independent scales 1 and 4^-e.
Qfield=S.QQ.frac_field('eps','L')
E,l4=Qfield.gens
@lru_cache(None)
def gamma(i):
    if i==0:return 1
    return S.prod(E+k for k in range(i)) if i>0 else 1/S.prod(E-k for k in range(1,-i+1))
def fall(x,n):return S.prod(x-k for k in range(n))

@lru_cache(None)
def F4(i,j,d):
    # denominator shift d. i,j powers (a+b)^i c^j in 114
    D=2+d-E
    if j:return (i-2*D+2+j)*F4(i,j-1,d)/4-F4(i+1,j-1,d)/4
    # d/dc F= ((2D−3) F−a d/da F)/c
    return (-1)**i*gamma(-d)*gamma(-1-d)*(fall(2*D-3,i)-4**(1+d)*l4*fall(D-2,i))/(2*i-2*D+3)
@lru_cache(None)
def sun(i,j,k,d,mass):
    D=2+d-E
    if mass==4:
        # symmetrized a^i b^j = (ab)^min (a^diff+b^diff)/2
        lo,hi=sorted((i,j))
        def powSum(n):
            if n==0:return 1
            if n==1:return S.Symbol('h')/2
            return S.Symbol('h')*powSum(n-1)-(U-S.Symbol('h')*c)*powSum(n-2)
        h=S.Symbol('h')
        expr=S.Poly((U-h*c)**lo*powSum(hi-lo),h,c,U)
        return sum(Qfield.from_sympy(v)*F4(l,k+m,d-r) for (l,m,r),v in expr.terms())
    if mass==1: j,k=k,j # flavor neutral line b
    # B(k+1,D-k-1) B(i+k+2-D,j+k+2-D) Gamma(i+j+k+3-2D)
    return int(S.factorial(k))/fall(D-1,k+1)*gamma(i+k-d)*gamma(j+k-d)/S.prod(i+j+k+3-2*D+p for p in range(k+1))
def moments(expr,mass,pinch=None):
    out=defaultdict(lambda:S.Integer(0))
    for z0 in S.expand(expr).as_ordered_terms():
        if z0==0: continue
        f=z0.as_powers_dict()
        i,j,k,d=(int(f[arg]) for arg in [a,b,c,U])
        assert min(i,j,k)>=0 and d<=0,(z0,i,j,k,d)
        out[i,j,k,-d]+=z0/a**i/b**j/c**k/U**d
    tot=0
    for (i,j,k,d),v in out.items():
        if pinch is None: val=sun(i,j,k,d,mass)
        else:
            val=1
            for n,(m,p) in enumerate(zip((1,1,4) if mass==4 else (1,0,1) if mass==1 else (1,1,0),(i,j,k))):
                if n==pinch:continue
                if m==0:val=0;break
                val*=gamma(p-1)*(l4*int(4**max(0,1-p))/int(4**max(0,p-1)) if m==4 else 1)
        tot+=Qfield.from_sympy(S.cancel(v).subs(e,S.Symbol("eps")))*val
    return tot
