"""Exact decision checks with conservative rounding and randomized optical controls."""
import z3 as z
from math import cos,sin,comb
from itertools import combinations
from random import Random
from score import eta,theta
def check(label,expect,*args):
    s=z.SolverFor('QF_NRA')
    s.add(*args)
    result=str(s.check())
    print(label,result)
    assert result==expect
# Units 1e-6. Y rounds to 0.0e-5 and s to 3.1e-5.
y,s,e,r,p,a,b,m,t,u=z.Reals("y s e r p a b m t u")
F='unsat';T='sat'
bounds=[2*y>=-1,2*y<=1,2*s>=61,2*s<=63,e>=2100,e<=2101]
check("rounding H0 could fail 2.57",F,*bounds,10000*y*y>=257**2*s*s)
check("rounding H1 within 2.58",F,*bounds,10000*(y+e)**2<=258**2*s*s)
# 2 log(100)<10, z_crit+z_.99<5, variance multiplier 101 with extra 10s in quadrature
check("rounding odds could fail with 10s",F,*bounds,e*(e+2*y)<=10*101*s*s)
check("rounding power could fail with 10s",F,*bounds,e**2<=25*101*s*s)
check("free signed bias cancels H1",T,*bounds,-e+b==y)
check("any sign fraction<=.03 clears absolute at y=0",F,*bounds,y==0,r*r<=z.Q(9,10000),
      (e*r)**2>=z.Q(257,100)**2*s*s)
check("programmed response differs with same r",F, a+r*b!=r*(a+b)+(1-r)*a)
check("unit visibility controller evades five-arm bound",F,p==1,4*p<=1+3*r,r<1)
box=[0<=p,p<=1,0<=a,a<=1,0<=b,b<=1,m==p*a+(1-p)*b,t==p*a*a+(1-p)*b*b,u==p*a**3+(1-p)*b**3]
check("mixture below second moment floor",F,*box,t<m*m)
check("mixture above first moment",F,*box,t>m)
check("positive variance on two rates",T,*box,t>m*m)
check("second localizing inequality fails",F,*box,(1-m)*(t-u)<(m-t)**2)
check("same third order different fourth",T,*box,m==z.Q(1,2),t!=z.Q(1,4))
# Direct enumeration of every mask. Diverse complex amplitudes, partial or destructive interference.
rng=Random(480)
for N in range(3,9):
    for _ in range(16):
        amp=[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for i in range(N)]
        B=sum(2*(amp[i]*amp[j].conjugate()).real for i,j in combinations(range(N),2))
        for r0 in [1,1-eta,0,.5]:
            value=0
            for j in range(N+1):
                c=r0**max(j-2,0)
                for mask in combinations(range(N),j):
                    I=c*abs(sum(amp[i] for i in mask))**2+(1-c)*sum(abs(amp[i])**2 for i in mask)
                    assert I>=0
                    value+=(-1)**(N-j)*(I+.37)
            assert abs(value-(r0-1)**(N-2)*B)<1e-11
print("384 mask families including background and destructive phases matched within 1e-11")
# A shared sign instead of independent signs changes the relative phase by zero.
assert abs(sum(cos((i-j)*theta) for i in [-1,1] for j in [-1,1])/4-(1-eta))<1e-14
assert all(cos((i-i)*theta)==1 for i in [-1,1])
print('independent and common phase kick controls passed')
