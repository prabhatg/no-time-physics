"""Independent exact tensor quadrature via integrated Lagrange cardinal polynomials."""
from fractions import Fraction as F
from pathlib import Path
def grid(lo,hi):
    nodes=[lo+F(i,8)*(hi-lo) for i in range(9)]
    for a in nodes:
        p=[1]
        for b in nodes:
            if b!=a:
                p=[(x-b*y)/(a-b) for x,y in zip([0]+p,p+[0])]
        yield a,sum(x*F(hi**i-lo**i,i) for i,x in enumerate(p,1))
unit=list(grid(0,1))
A=[[0]*3 for i in range(3)]
for u,wu in grid(-1,1):
    for q,wq in unit:
        r2=(1-u*u)*q
        # low and high v at fixed transverse radius
        L=r2/(1+u)-1 if u!=-1 else 2*q-1
        H=1-r2/(1-u) if u!=1 else 1-2*q
        for y,wy in unit:
            v=L+(H-L)*y
            t=(u+v)/2
            for z,wz in unit:
                r=z*(H-v)/2
                weight=wu*wq*wy*wz*(1-u*u)*(H-L)*(H-v)*r*F(3,8)
                for i,g in enumerate([1,-r*r*(r2+u*u)/12,-r*r*r2/12]):
                    for j,h in enumerate([r,2,30*t*(t+r)]):
                        A[i][j]+=weight*g*h
out=[list(map(F,l.split())) for l in Path('cut.log').read_text().splitlines()]
assert A==out[:3]
a,b,c=A[0]
assert a>0
for (x,y,z),[p] in zip(A[1:],out[3:],strict=True):
    R=15*a*a-b*c
    I=-a*(b+c)
    dR=30*a*x-b*z-y*c
    dI=-x*(b+c)-a*(y+z)
    assert (R*dI-I*dR)/(R*R+15*I*I)==p
print('phase ratio',out[3][0]/out[4][0])
