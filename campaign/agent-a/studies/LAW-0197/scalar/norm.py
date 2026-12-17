"""Rational norm control. The arithmetic follows the polarization argument in README."""
from fractions import Fraction as F
from grid import grid
S=10**10
def cloud(L,J):
    line=list(map(int,grid(8,L,J,0,2).split()))
    w,b=line[5:5+L],line[5+L:]
    # n>=25. Every squared norm ratio <=8/(25-8-.01)<1/2.
    z=F(1)
    loss=8*S
    for n in range(24,0,-1):
        gap=n*S-S//100-loss
        assert gap>0
        def cost(i):
            r=F(0)
            for q in range(L):
                k=(i-q)%L
                r+=F((b[i]*b[k])**2,gap+n*(w[q]-S)+w[k]-S)
            return n*r/(L*J*J)
        c=max(map(cost,range(L)))
        loss=-(-c.numerator//c.denominator)
        z=(1+z)*F(loss,gap)
    p=1/(1+z)
    assert p>F(58,100)
    print(L,J,'vacuum floor in millionths',int(p*10**6))
for L in (32,48,64):
    for J in (1,2):cloud(L,J)
