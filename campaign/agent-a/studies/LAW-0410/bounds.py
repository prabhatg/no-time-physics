"""Rational enclosures for all complex phases, at 10^7 to 10^12 GeV."""
from fractions import Fraction as F
from math import isqrt
from data import raw,err,interp
import z3 as z
def root(x):
    scale=10**20
    a=isqrt(x.numerator*scale**2//x.denominator)
    assert F(a,scale)**2<=x<F(a+1,scale)**2
    return F(a+1,scale)
def ends(idx,nsig):
    rows=[]
    for j in idx:
        rows.append([F(str(raw[i,j]))*10**0/F(10**exp) for i,exp in enumerate([6,5,4,3,2,0,0,2,3,0,6,4,2])])
    er=[[F(str(err[i,j]))/10**exp for i,exp in enumerate([6,5,4,3,2,0,0,2,3,0,6,4,2])] for j in idx]
    return [[a+b*nsig*sign for a,b in zip(row,s)] for sign in [-1,1] for row,s in zip(rows,er)]
def box(j,f0,f1,n):
    L,R=ends([j],n),ends([j+1],n)
    data=[[(1-f)*a+f*b for a,b in zip(l,r)] for f in [f0,f1] for l,r in zip(L,R)]
    return [list(map(op,zip(*data))) for op in [min,max]]
def gap(l,h,delta=0,Q=None):
    u,d,s,c,b=h[:5]
    q=root(h[7]**2+h[8]**2) if Q is None else Q
    r=(root(d*d+s*s+b*b)+2*delta)/l[5]
    v=root(s*s+b*b*q*q)
    w=((1+r*r)*v+2*r*c+2*delta)/((1-r*r)*l[4])
    assert 0<r<1 and 0<w<1 and 0<=q<1
    # sqrt(1-y) >= 1-y
    return l[2]*(1-q*q)*(1-w*w)-d-r*(c+u)-2*delta-b*q*w
def margin(l,h):
    def search(corr):
        a,b=0,(10**5 if corr else 180000)
        for _ in range(20):
            t=(a+b)//2
            p=gap(l,h,F(t,10**9)) if corr else gap(l,h,0,F(t,10**6))
            if p>0:a=t
            else:b=t
        return a
    return float(gap(l,h)),search(True),search(False)
for n in [0,5,10,15,20]:
    rows=[margin(*box(j,F(i,16),F(i+1,16),n)) for j in range(2) for i in range(16)]
    g,d,q=map(min,zip(*rows))
    print('box',n,'minimum slack %.8g'%g,'D-only defect floor x1e-9',d,'q floor x1e-6',q)
    if n<=5:assert g>0 and d>0
for M in [1e7,5.1397436e8,1e9,1e12]:
    a,b=interp(M)
    l=h=[F(str(i)) for i in a]
    print('central M %.7g margin %.6g defect x1e-9 %d q x1e-6 %d'%(M,*margin(l,h)))
# independent symbolic tests on scalar reductions
x,y,u,d,e=z.Reals('x y u d e')
def test(label,*a,want=z.unsat):
    s=z.SolverFor("QF_NRA");s.set(timeout=5000);s.add(*a)
    r=s.check(); print(label,r)
    assert r==want
eq=[u==1+x*y,d==x+y,e==x+9*y]
test('bad trace',*eq,x==z.Q(1,4),y==z.Q(1,10),9*d-e!=x*(8*u+d-e),want=z.sat)
test('correct trace',*eq,9*d-e!=x*(8*u+x*(d-e)))
test('small root unique',x>=0,x<=1,y>=0,y<=1,e>=d,e-d<4*u,
     9*d-e==x*(8*u+x*(d-e)),9*d-e==y*(8*u+y*(d-e)),x!=y)
test('Goldstone factor',x!=1,1+x/(1-x)!=1/(1-x))
test('sum bound',x>=0,y>=0,u>=0,x*y>=u*u,x+y<2*u)
test('index',8+2*35+2>=152)
test('charge',2*(3*x-3*y)==0,x!=y)
