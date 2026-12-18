"""Exact outward bounds on an arbitrary slab. Energy units are the lattice hopping."""
from fractions import Fraction as F
from math import comb
from flint import arb as A,ctx
ctx.prec=145
p=F(22,7)
B=p*(384+96*F(49,20))
assert A.pi()<A(22)/7 and F(49,20)**2>6 and B<1947
print('B upper',B)
def tail(c2,g,w,s=0):
    return c2*(p+(B+p*s)/w)**2/g**2
def out(x):
    return (x*10**10).__floor__()
def up(x):
    return (x*10**10).__ceil__()
for t in (2,4,6):
    for N in [1,2,4,8,16,64]:
        S=sum(t**(2*j) for j in range(N));c2=F(t**(2*N),S)
        assert t*t-1<c2<=t*t
        print('t N c^2 first,last fractions',t,N,*('%.10g'%float(x) for x in (c2,F(1,S),F(t**(2*N-2),S))))
        for g in [1,100,1000,10000,10**6]:
            w=F(1,10)
            L=max(0,1-tail(c2,g,w))
            # Independent ground-state defect certificate
            D=0
            if 9*g>111:
                d=F(29*g,2)
                D=max(0,1-c2*(1/d+(F(28,9*g-111)+314/d)/w)**2)
            print('g A lower any/ground B upper in 1e-10',g,out(L),out(max(L,D)),up(w*w/c2))
            if g==10**6:assert L>F(986,1000)
            if g==10000:assert D>F(977,1000)
for L in (4,8,32,128,512,2048):
    # k within cube radius .025, each spin and flavor; closed cut |omega| <= .1
    n=(F(L,40)/(2*p)).__floor__()
    print('period momenta per bad corner total',L,(2*n+1)**3,7*(2*n+1)**3)
cube=1-tail(36,10**6,F(1,20),F(1,20))
assert 3*F(1,40)**2<F(1,20)**2 and cube>F(94,100)
rho=7*32*(F(1,40)/p)**3*cube
print('cube weight and unwanted weight per spatial site lower 1e-10',out(cube),out(rho))
for g in [1000,10000,10**6]:
    eps=6*p/g
    if 2*eps+2*eps**2<1:
        gap=4*(1+eps)*6*B/(g*(1-2*eps-2*eps**2))
        print('conditional neutral upper 1e-10',g,up(gap))
for j in [1,2,3,4,8,16]:
    # axial k=2pi/32 for a clean target; c0 is a corner
    k=A.pi()/16
    t=1-k.cos(); e=k.sin()
    leakage=t**(2*j)/sum(t**(2*i) for i in range(j))/(e/10)**2
    print('target depth, energy, outside 10pct',j,e.str(9),leakage.str(9))
