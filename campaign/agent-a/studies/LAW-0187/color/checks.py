from z3 import *
def check(name,*bad,expected=unsat):
    s=Solver();s.add(*bad);r=s.check()
    print(name,r);assert r==expected
u,v,x,y,a,b,c,d,p,q=Reals('u v x y a b c d p q')
check('Gram cut',(a*a+b*b)*(c*c+d*d)<(a*c+b*d)**2)
check('Nonnegative feature norm',2*(x*x+y*y)<(x+y)**2)
check('Completed two-corner feature',2*((x-u)**2+(y-u)**2)!=(2*u-x-y)**2+(x-y)**2)
check('Schur refactor',u>0,d>0,u*u*(1-(u-d)/u)*(1-(u-a)/u)-b*b!=a*d-b*b)
check('Direct Haar cap',10*x>=9,11*x<=9)
check('One-step curvature',p>=0,q>=0,(p+q)*(p*x*x+q*y*y)<(p*x+q*y)**2)
check('An additional spectral weight can curve the lag',p>0,q>0,x>0,y>0,x<1,y<1,
      (p+q)*(p*x*x+q*y*y)>(p*x+q*y)**2,expected=sat)
check('2D character gap',9*a*a<=RealVal('6.39'),a>=RealVal('0.844'))
check('Same pure control cancels',u+(a-b)-(u+(c-b))!=a-c)
# Temporal hits can share a plaquette only if the parallel links differ by a
# one-fine-step transverse displacement at fixed time.
r,j,k,s=Ints('r j k s')
check('Opposite legs never share a fine plaquette',r>=1,r<=3,j>=0,j<4,k>=0,k<4,j==k,
      Or(2*r==1,2*r==11))
check('Links within one leg never share a plaquette',j>=0,j<4,k>=0,k<4,j!=k,j%8==k%8)
