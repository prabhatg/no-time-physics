"""Unperturbed canonical response. Rational joint probabilities and interval bounds."""
from math import comb, factorial
from fractions import Fraction as F
from functools import lru_cache
from flint import arb as A, ctx
ctx.prec=384
J=84
M=192
def g(k):
    return min(F(1), F(4,k+1))
def gate(k):
    return A(1) if k<4 else A(4)/(k+1)
def small(L,t):
    # Single tagged walk on a cycle by repeated application of a symmetric transition.
    P=[1]+[0]*(L-1)
    for _ in range(t):
        P=[P[i-1]+2*P[i]+P[(i+1)%L] for i in range(L)]
    N=8*L
    D=4**t
    mu=sum(comb(N,i)*(L-1)**(N-i)*g(i) for i in range(N+1))/L**N
    brute=0
    for x in P:
        # Integer numerator of joint probability of counts i,j at the two tagged sites.
        W={(0,0):1}
        for _ in range(N):
            V={}
            for (i,j),w in W.items():
                for a,b,q in [(0,0,(L-2)*D+x),(1,0,D-x),(0,1,D-x),(1,1,x)]:
                    y=(i+a,j+b)
                    V[y]=V.get(y,0)+w*q
            W=V
        assert sum(W.values())==(L*D)**N
        brute+=sum(w*g(i)*g(j) for (i,j),w in W.items())/(L*D)**N-mu**2
    z=[g(i) for i in range(N+1)]
    h=F(0)
    for j in range(1,N+1):
        z=[b-a for a,b in zip(z,z[1:])]
        a=sum(comb(N-j,i)*(L-1)**(N-j-i)*x for i,x in enumerate(z))/L**(N-j)
        h+=comb(N,j)*a*a*sum((F(x,D)-F(1,L))**j for x in P)/L**j
    assert brute==h and h>=0
    return h

# Mean count 8. All finite examples below satisfy 8L>=J unless small.
def sym(b):
    return A(0,b.upper())
@lru_cache(None)
def coeff(L):
    N=8*L
    # Binomial and Poisson mass omitted beyond M bounded by factorial moment.
    tail=A(8)**(M+1)/factorial(M+1)
    u=A(1)/L if L else None
    z=[gate(i) for i in range(M+J+1)]
    vals=[]
    for j in range(1,min(N,J)+1 if L else J+1):
        z=[b-a for a,b in zip(z,z[1:])]
        pr=(1-u)**(N-j) if L else A(-8).exp()
        a=A(0)
        kmax=min(M,N-j) if L else M
        for k in range(kmax+1):
            a+=z[k]*pr
            pr*=F1(N-j-k,(L-1)*(k+1)) if L else F1(8,k+1)
        if kmax==M:
            a+=sym(2**j*tail)
        if j>=2:
            vals.append(a*a*(F1(comb(N,j),L**j) if L else F1(8**j,factorial(j))))
    return vals
def F1(n,d):
    return A(n)/d

def law(L,t):
    b=A(1)/4**t
    if L:
        support=min(L,2*t+1)
        P=[A(0)]*support
        for i in range(2*t+1):
            P[i%support]+=b
            b=b*(2*t-i)/(i+1)
        X=[x-A(1)/L for x in P]
        missing=L-support
    else:
        X=[]
        for i in range(2*t+1):
            X.append(b)
            b=b*(2*t-i)/(i+1)
        missing=0
    assert sum(X).contains(F1(missing,L) if L else 1) or sum(X).overlaps(F1(missing,L) if L else A(1))
    # Polynomial evaluation by Horner, using the compressed support.
    vals=coeff(L)
    def poly(x):
        y=A(0)
        for a in reversed(vals): y=y*x+a
        return y*x*x
    c=sum(map(poly,X))
    if missing: c+=missing*poly(-A(1)/L)
    # For j >= 85, |Delta^j p| <= 4+3+2j+binom(j,2) <= (j+2)^2.
    # S_j <= 1, successive majorants decrease by at least a factor 2.
    if not L or 8*L>J:
        c+=sym(2*F1(8**(J+1)*(J+3)**4,factorial(J+1)))
    assert (c>0 or (L==2 and t>0 and c.contains(0))) and c.rad()<A('1e-32')
    return c
def fmt(x):
    return '%.11g'%float(x)
print('joint multinomials vs expansion, exact matches')
for L in (2,3,4):
    out=[]
    for t in (0,1,2,4):
        f=small(L,t)
        c=law(L,t)
        assert c.overlaps(F1(f.numerator,f.denominator))
        out.append(fmt(f))
    print(L,*out)
print('a2',fmt(coeff(0)[0]))
print('fixed t L C_infinite C_finite relative_error pass1pct')
for t in (0,1,4,16):
    b=law(0,t)
    for L in (8,32,128,512,2048):
        c=law(L,t)
        e=c/b-1
        ok=abs(e)<A('.01')
        assert ok or abs(e)>A('.01')
        print(t,L,fmt(b),fmt(c),fmt(e),int(ok))
print('lag r=t/L^2, L, t, finite/line, L*C_finite, L*C_line, limiting ratio, pass1pct')
for r in (A(1)/8,A(1)/2):
    theta=2*sum((-2*A.pi()**2*r*j*j).exp() for j in range(1,11))
    theta+=sym(4*(-2*A.pi()**2*r*121).exp())
    factor=theta*(2*A.pi()*r).sqrt()
    for L in (8,16,32,64):
        t=int(float(r)*L*L)
        c=law(L,t)
        b=law(0,t)
        ok=abs(c/b-1)<A('.01')
        assert ok or abs(c/b-1)>A('.01')
        print(fmt(r),L,t,fmt(c/b),fmt(L*c),fmt(L*b),fmt(factor),int(ok))
