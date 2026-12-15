"""Positive expansion different from build.py. Integer walk counts, interval calibration."""
from fractions import Fraction as F
from math import comb
from functools import cache
class I:
    def __init__(self,l,h=None):
        self.l=F(l);self.h=F(l if h is None else h)
        assert self.l<=self.h
    def __add__(self,o):
        v=box(o)
        return I(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,o):return self+(-box(o))
    def __rsub__(self,o):return box(o)+(-self)
    def __mul__(self,o):
        v=box(o)
        vals=[x*y for x in (self.l,self.h) for y in (v.l,v.h)]
        return I(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(self,o):
        v=box(o)
        assert v.l>0
        return self*I(1/v.h,1/v.l)
    def __repr__(self):
        n=10**9
        return f'[{self.l*n//1},{-(-self.h*n//1)}]'
def box(o):return o if isinstance(o,I) else I(o)
@cache
def walk(t,j):
    if t==0:return int(j==0)
    if abs(j)>t:return 0
    return walk(t-1,j-1)+2*walk(t-1,j)+walk(t-1,j+1)
@cache
def pair(t,j,f,g):
    return sum(comb(t,k)*walk(k+f,j)*walk(t-k+g,0) for k in range(t+1))
@cache
def counts(t,j,f,g):
    return sum(comb(t,k)*pair(k,j,f,g)*pair(t-k,0,0,0) for k in range(t+1))
@cache
def moment(p,j,f,g):
    # Expect x1^f x2^g cos(j theta1) / A^p
    D=112 if p<=6 else 240
    num=0
    for t in range(D):
        v=counts(t,j,f,g)
        num=32*num+comb(t+p-1,p-1)*v
    y=F(num,32**(D-1)*4**(f+g))
    ratio=F(D+p,2*(D+1))
    assert ratio<1
    tail=F(comb(D+p-1,p-1),2**D)/(1-ratio)
    return I(y,y+tail)
def from_walk(m,h,j):
    # D=A+x1/8. Expand (D/A)^2 using positive coefficients.
    return sum(F(comb(2*h,t),8**t)*moment(2+2*m+t,j,m+t,m)
               for t in range(2*h+1))*F(4**(m*h),64**m)
M={}
for row in open('moments.txt'):
    m,h,j,l,r=map(int,row.split())
    check=from_walk(m,h,j)
    assert F(l,10**16)<=check.l<=check.h<=F(r,10**16)
    M[m,h,j]=I(F(l,10**16),F(r,10**16))
assert len(M)==14
def mom(u,m=0):
    return [M[m,0,j]+u*M[m,1,j] for j in range(4-m)]
def read(u,r,s):
    a,b,c,d=mom(u)
    x,y,z=mom(u,1)
    Z=a+r*b+s*c
    X=x+r*y+s*z
    q=(b+r*(a+c)/2+s*(b+d)/2)/Z
    k=(r*b+4*s*c)/Z
    return q,k,X/Z,k-(r*y+4*s*z)/X
q,k,x,t=read(0,F(1,2),F(1,4))
print('intervals in billionths')
print('reference q K X/Z (X/Z)"/(X/Z)',q,k,x,t)
def solve(u):
    a,b,c,d=mom(u)
    A=(a+c)/2-q*b; B=(b+d)/2-q*c; C=q*a-b
    D=b*(1-k); E=c*(4-k); G=k*a
    den=A*E-D*B
    r=(C*E-G*B)/den
    s=(A*G-D*C)/den
    print('u r s',u,r,s)
    out=read(u,r,s)
    print('new q K X/Z (X/Z)"/(X/Z)',*out,'fractional curvature ratio',(-out[3])/(-t))
    return r,s,out
r,s,out=solve(F(1,8))
assert 0<r.l and 0<s.l and r.h+s.h<1
assert 100*(-out[3]).h<99*(-t).l
assert 100*out[2].l>101*x.h
def positive(m,h,j):
    return sum(F(comb(h,t),8**t)*moment(2+2*m+t,j,m+t,m)
               for t in range(h+1))/64**m
V={}
for row in open('more.txt'):
    m,h,j,l,r=map(int,row.split())
    check=positive(m,h,j)
    assert F(l,10**16)<=check.l<=check.h<=F(r,10**16),(m,h,j)
    V[m,h,j]=I(F(l,10**16),F(r,10**16))
assert len(V)==42
def val(m,h,k=0):
    a,b,c=[V[m,h,i] for i in range(3)]
    if k:return b/2+c
    return a+b/2+c/4
for h in [4,8,16,24,32]:
    # dG_ii=L, every insertion of a homogeneous intensity degree j gives L^j.
    mu=val(1,2)/(val(1,h)*(h*h//4))
    def quantity(m,k=0,isB=False):
        t=1 if not m else 3 if isB else 4
        v=1 if not m else (h//2+1)**2 if isB else h+1
        return val(m,0,k)+t*val(m,2,k)+mu*v*val(m,h,k)
    Z=quantity(0)
    K=quantity(0,1)/Z
    I0=quantity(1)
    tA=K-quantity(1,1)/I0
    tB=K-quantity(1,1,True)/I0
    print('degree mu K X/Z tA tB rel',h,mu,K,I0/Z,tA,tB,(tA-tB)/(-tA),flush=True)
    assert mu.l>0 and tA.h<0 and (tA-tB).l>0 and ((tA-tB)/(-tA)).l>F(1,100)
    assert Z.h<8
