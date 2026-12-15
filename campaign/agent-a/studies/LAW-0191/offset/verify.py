"""Separate certificate checker. No numerical quadrature or imports from generator."""
from fractions import Fraction as Q
import sympy as s
from pathlib import Path
def ratios(N,F):
    lo=hi=F
    l=h=F
    yield lo,hi
    for n in range(N+1):
        den=3*(n+1)
        a=(4*n+2)*F
        b=n*F*F
        l,h=(a*l-b)//(den*l),-((b-a*h)//(den*h))
        assert 0<l<=h<=F
        lo,hi=(lo*l)//F,(hi*h+F-1)//F
        yield lo,hi
N,F,A,B,W=map(int,Path('partial.txt').read_text().split())
assert (N,F)==(100000,10**30)
# Derive contraction directly from raw propagator angles, without T coefficients.
# X=3a-2, Y=3b-2. E[x^n X], E[x^n xX], E[x^n(1-X^2)]
def raw(n,x,y,z):
    h=3*y-2*x
    j=3*z-2*y
    k=12*y-9*z-3*x
    return 4*(n+1)*(18*x**4-z**2*(18*j*j-2*k*k+9*k*(y+j)))+27*y**2*(x-h)*(-x-3*h)
# raw denominator 162. Independent derivation of interval constants.
a,b,c,d=s.symbols('a b c d')
P=s.Poly(raw(d,a,b,c),a,b,c,d)
assert all(i+j+k==4 and l<=1 for i,j,k,l in P.monoms())
norm=sum(abs(int(t))*(N if m[3]==0 else N*(N-1)//2) for m,t in P.terms())
v=list(ratios(N,F))
assert all(0<l<=h<=F for l,h in v)
width=max(h-l for l,h in v)
point=4*width*F**3*sum(abs(int(t))*(1 if m[3]==0 else N) for m,t in P.terms())
assert all(raw(i,v[i][0],v[i+1][0],v[i+2][0])>point for i in range(N))
S=sum(raw(i,v[i][0],v[i+1][0],v[i+2][0]) for i in range(N))
err=4*width*F**3*norm
pl,ph=(Q(S+j*err,162*F**4) for j in [-1,1])
gl,gh=(Q(A+j*B,18*F**4) for j in [-1,1])
assert gl<=ph and pl<=gh and max(ph-pl,gh-gl)<Q(1,10**11)
# Initial ratio bounds for induction
l,h=v[N]
L,H=v[N+1]
assert Q(L,h)>=1-Q(1,2*N) and Q(H,l)<=1-Q(1,2*N)+Q(1,N**2)
# Normalize the massless series by M_n^4, x=1/n.
x,u,w=s.symbols('x u w')
expr=s.cancel(raw(1/x,1,1-x/2+u*x*x,1-x+w*x*x)/162)
terms=s.Poly(expr,x,u,w)
assert terms.eval(x,0).as_expr()==s.Rational(4,3)
bound=sum(abs(Q(t))*4**k*Q(1,N)**(i-1) for (i,j,k),t in terms.terms() if i)
assert bound<7
# Ratio recursion at lower/upper ends and n^2 M_n^4 drift.
def positive(f):
    # polynomial interval [0,1/N] with lowest nonzero power factored out
    num,den=s.fraction(s.factor(f))
    if den.subs(x,0)<0:num,den=-num,-den
    for p in (num,den):
        cc=list(reversed(s.Poly(p,x).all_coeffs()))
        while cc and cc[0]==0:cc.pop(0)
        assert cc and cc[0]>sum(abs(y)*Q(1,N)**i for i,y in enumerate(cc) if i),p
nextX=x/(1+x)
rlo=1-x/2
rhi=rlo+x*x
advance=lambda r:(4+6*x-(1+x)/r)/(3+6*x)
positive(advance(rlo)-(1-nextX/2))
positive(1-nextX/2+nextX**2-advance(rhi))
positive(rlo*(1-nextX/2)-(1-x))
positive((1-x+4*x*x)-rhi*(1-nextX/2+nextX**2))
positive((1+x)**2*rlo**4-1+3*x**2)
positive(1+5*x**2-(1+x)**2*rhi**4)
dl=N*N*Q(l,F)**4*(1-Q(3,N-1))
dh=N*N*Q(h,F)**4/(1-Q(5,N-1))
lo=pl+dl*(Q(4,3)-Q(7,N))/N
hi=ph+dh*(Q(4,3)+Q(7,N))/(N-1)
assert Q(633670164018,10**12)<lo<hi<Q(633670164612,10**12)
print('partial x 10^13',int(pl*10**13),int(ph*10**13)+1)
print('total x 10^12',int(lo*10**12),int(hi*10**12)+1)
