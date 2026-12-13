"""Symbolic n>=1 displacement insertions, cross-checking the first heat moments.
P and T denote (eps)_n and (2 eps)_n. Gamma(eps)^2 remains outside.
"""
import sympy as S
import heat as h
from functools import lru_cache
from collections import defaultdict
from math import factorial
K=S.QQ.frac_field("eps","n","P","T","L")
E,N,P,T,L=K.gens
a,b,c,U,y=h.a,h.b,h.c,h.U,h.y
def rise(x,m):
    if m>=0:return S.prod(x+i for i in range(m))
    return 1/S.prod(x-i for i in range(1,1-m))
def grow(r,k,j):
    return (P if r==1 else T)*rise(r*E+N,k-j)/rise(r*E,k)
def gam(m):return rise(E,m)
@lru_cache(None)
def master(i,j,d):
    # (a+b)^(n+i) c^j U^(-2+eps-d)
    D=2+d-E
    if j:return ((N+i-2*D+2+j)*master(i,j-1,d)-master(i+1,j-1,d))/4
    return gam(-d)*gam(-1-d)*(grow(2,-1-2*d,-i)-4**(1+d)*L*grow(1,-d,-i))/(2*(N+i)-2*D+3)
@lru_cache(None)
def sym(i,j):
    lo,hi=sorted((i,j));s=S.Symbol('s')
    def power(m):
        if m==0:return 1
        if m==1:return s/2
        return s*power(m-1)-(U-s*c)*power(m-2)
    return S.Poly((U-s*c)**lo*power(hi-lo),s,c,U).terms()
@lru_cache(None)
def moment(m,p,i,j,k,d,z):
    D=2+d-E
    if p is not None:
        val=1;r=offset=0
        for ix,(mass,l) in enumerate(zip({4:(1,1,4),1:(1,0,1),0:(1,1,0)}[m],[i,j,k])):
            if ix==p:continue
            if not mass:return 0
            val*=gam(l-1)
            if mass==4:val*=L*K.from_sympy(S.Integer(4)**(1-l))
            if (ix==2)==(m==1):r+=1;offset+=l-1
        assert r
        return val*grow(r,offset,z)
    if m==4:
        return sum(K.from_sympy(v)*master(l-z,k+t,d-r) for (l,t,r),v in sym(i,j))
    if m==1:j,k=k,j
    val=factorial(k)*gam(i+k-d)*gam(j+k-d)/h.fall(D-1,k+1)
    off=i+j+k-1-2*d
    if m==0:return val*grow(2,off,z)/rise(2*E+off,k+1)
    return val*grow(1,j+k-d,z)/rise(2*E+off+N-z,k+1)
def sector(m):
    z=list(map(S.Integer,{0:[1,-1,0],4:[1,1,-2],1:[1,0,-1]}[m]))
    nd=[S.sqrt(y),-S.sqrt(y),0] if m!=1 else [0]*3
    sun,pins=h.kernel(z,z,nd,m==1)
    total=0
    for p,series in [(None,sun)]+pins:
        parts=defaultdict(int)
        for term in S.expand(series[2]).as_ordered_terms():
            f=term.as_powers_dict()
            i,j,k,d,l=[int(f[v]) for v in (a,b,c,U,y)]
            assert l in (0,1)
            parts[i,j,k,-d,l]+=term/a**i/b**j/c**k/U**d/y**l
        for key,v in parts.items():
            val=K.from_sympy(S.cancel(v).subs(h.e,S.Symbol('eps')))
            total+=val*((-N)**key[-1])*moment(m,p,*key)
    return total
if __name__=='__main__':
    total=0
    for m in (0,4,1):
        contribution=sector(m)
        print(m,S.factor(K.to_sympy(contribution)),flush=True)
        total+=contribution*(8 if m==1 else 1)
    pred=8*(E+N)*(E+N+1)/((E-1)*(2*E+2*N+1))*(2*P*(L*(4*E**2+5*E*N+2*E+N*N)-6*E**2-8*E*N-3*E-2*N*N-N)+T*(2*E+N)*(2*E+N+1))
    assert total==pred
    print('all n, stripped times (-1)^n n!',S.factor(K.to_sympy(total)))
    eps,n,H,l=S.symbols('eps n H l')
    value=K.to_sympy(total).subs({'L':1-2*l*eps,'P':eps*(1+H*eps),'T':2*eps*(1+2*H*eps)})
    # Removed (n-1)! from both rising factorials. H=H_(n-1).
    coeff=S.factor(S.limit(value/(n*eps**2),eps,0))
    print('finite times (-1)^n',coeff)
    assert S.cancel(coeff-16*n*(n+1)/(2*n+1)*(2*n*l-(n+1)*(H+1/n)))==0
    import mpmath as mp
    mp.mp.dps=45
    x=2/mp.sqrt(3)-1
    def series(x,cut):
        terms=[(-x)**k*16*k*(k+1)/(2*k+1)*(2*k*mp.log(2)-(k+1)*mp.harmonic(k)) for k in range(1,cut+1)]
        return sum(terms),sum(t/(k+2) for k,t in enumerate(terms))
    C,avg=series(x,64)
    assert max(abs(i-j) for i,j in zip(series(x,48),(C,avg)))<1e-32
    a2=-C/(2*mp.pi**2)-32*mp.log(2)*x/(mp.pi**2*(1+x)**3)
    mean=-avg/(2*mp.pi**2)-16*mp.log(2)*x/(mp.pi**2*(1+x)**2)
    print('u*, packet, A2/N, mean/N',*[mp.nstr(v,13) for v in (x,C,a2,mean)])
    for r in (1,2):
        k=mp.mpf(r+1)/r
        gap=r*(a2-k*(mean-a2)/x)
        print('N, G2, shift/g²',r,mp.nstr(gap,14),mp.nstr(-gap*(1+x)**3/(16*k),14))
