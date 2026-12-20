"""Independent LAW-0369 check. All quantities dimensionless, c=1."""
from fractions import Fraction as F
from math import pi, cos, sqrt, exp, fsum

models = {'one': ((F(1),F(1)),),
          'two': ((F(1,3),F(1,3)), (F(1),F(3)))}

def response(poles,x):
    excess = sum(a*x/(x+s) for a,s in poles)
    slope = sum(a*s/(x+s)**2 for a,s in poles)
    return 1+excess, slope, 1+F(4,3)*excess

def mutual(r,b,h,m,N):
    # Midpoint rule after integration over common azimuth.
    terms = []
    for i in range(N):
        c=cos(2*pi*(i+.5)/N)
        d=sqrt(r*r+b*b+h*h-2*r*b*c)
        terms.append(c*exp(-m*d)/d)
    return (2*pi)**2*r*b*fsum(terms)/N

def compensated(h,m,N):
    rings=((1,1),(2,-.25))
    return fsum(j*k*mutual(r,b,h,m,N) for r,j in rings for b,k in rings)

if __name__=='__main__':
    for name,poles in models.items():
        for x in (0,1,4):
            trans,slope,dust=response(poles,x)
            print(name,x,'TT and beam factor',trans,'slope',slope,'dust factor',dust)
            if x==0: assert trans==dust==1
            if x==1: assert (trans,slope,dust)==(F(3,2),F(1,4),F(5,3))
    assert response(models['one'],4)!=response(models['two'],4)
    for h in (.5,1.,2.):
        for name,poles in models.items():
            def factor(N):
                return 1+fsum(float(a)*compensated(h,sqrt(s),N) for a,s in poles)/compensated(h,0,N)
            a,b=factor(256),factor(512)
            assert abs(a-b)<1e-11
            print('gap',h,name,'ring ratio %.9f'%b)
