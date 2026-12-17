from z3 import *
from itertools import product
from sympy import Matrix, I, eye, kronecker_product, trace, zeros, Rational
def check(name,*hyp,expected=unsat):
    z=SolverFor("QF_NRA")
    z.set(timeout=15000)
    z.add(*hyp)
    status=z.check()
    assert status==expected,(name,status)
    print(name,status)
w,r,d,x,y,h,c,a,b,m,z,u,s,lp,q=Reals('w r d x y h c a b m z u s lp q')
check('scalar Ward',h>0,w*h==h*h, w!=h)
check('Wilson trace',x==2*h*c, y==c*c-h*h,
      w*(h*h-c*c)+2*c*h*x!=x*x-w*y)
check('Wilson sum',d==w*w+s, s-w*(4-w)!=d-4*w)
check('Wilson self energy',w>0,d>0,2*w*x==2-(d-4*w)/d,x!=1/(2*w)+2/d)
check('scalar longitudinal cancellation',x>0,z*x==x*x,z!=x)
check('Wilson longitudinal cancellation',w>0,x==2*w,z==x/2,z!=w)
check('scalar broken seagull control',x>0,4*x-x!=-x,expected=sat)
check('chiral pole log',z>0,x==4*z,y==2*(z-z/2),x-y!=3*z)
check('gauge-independent log',x==4-(1-z),y==z,x-y!=3)
check('chiral violating control',m>0,h==m,2*h!=0,expected=sat)
gate=[w>=0,w<=4,r>=1,r*r>=(w-1)**2,r*r<=1+w*w,d*r==2*(r+w-1),m>0,m<=2]
check('bounded overlap',*gate,Or(d<0,d>4))
check('outer corners',w>0,w<=8,r>0,r*r==(w-1)**2,d*r==2*(r+w-1),w>=2,d!=4)
check('no extra zero',w>0,w<=8,r>=1,r*r>=(w-1)**2,d*r==2*(r+w-1),d<=0)
check('Wilson vacuum sign',m>0,w>0,y>=0,2*w+m*m+2*m*w+y<=2*w+m*m)
check('ratio at small w',*gate,w<=1,d>3*w)
check('ratio at larger w',*gate,w>=1,d>2*w)
for lo,hi,lim in [(0,1,3),(1,4,2)]:
    check('vacuum pair '+str(lo),lo<=w,w<=hi,d>=0,d<=lim*w,
      x==m*m+2*w,y==m*m+2*(8-w),m>0,m<=2,
      h==m*m+(1-m*m/4)*d,0<=c,c<=4,2*h*c>x*y)
check('matched flux',x>0,y>x, (x+y)**2<=4*x*y)
check('bare spectral coincidence',m>0,m<2,r>1,
      (m*m+(1-m*m/4)*(2+2/r))==4)
check('charged pair vectorlike',q!=0,q**3+(-q)**3!=0)
check('unpaired singlet anomalous',q!=0,q**3==0)
# Subgroup anomalies for two left Weyl hypercharge witnesses.
for Y in [(1,-4,2,-3,6,0),(1,-2,0,-3,2,4)]:
    a,b,c,d,e,f=Y
    # SU(3)^3, SU(3)^2U(1), SU(2)^2U(1), mod-two, gravitational, U(1)^3
    defects=(2-1-1,2*a+b+c,3*a+d,(3+1)%2,
             *(sum(n*t**j for n,t in zip([6,3,3,2,1,1],Y)) for j in (1,3)))
    assert all(k*t==0 for t in defects for k in [-4,-3,-2,-1,1,2,3,4])
    print('charges',*Y,'defects',*defects)
# SU(3) color factor at one loop from the fundamental generators.
T=[]
for i,j in [(0,1),(0,2),(1,2)]:
    for a in [1,I]:
        g=zeros(3)
        g[i,j]=a;g[j,i]=a.conjugate()
        T.append(g/2)
from sympy import diag,sqrt
T+=[diag(1,-1,0)/2,diag(1,1,-2)/(2*sqrt(3))]
assert all(trace(g*h)==(Rational(1,2) if i==j else 0)
           for i,g in enumerate(T) for j,h in enumerate(T))
assert sum([g*g for g in T],zeros(3))==4*eye(3)/3
print('SU(3) one loop Casimir 4/3')
# Physical-mass tensor inequality from LAW-0201:
# G>0, 2 pi G(q-4 C) <= 3 C q with q soft squared charge.
G,C,q,p,a,t,k=Reals('G C q p a t k')
check('contact budget',G>0,C>0,a>0,p>3,q>=8*C,t>0,5*k>6,
      2*p*G*(q-4*C)<=3*C*q,C*k<=a*a*t,
      6*G>5*a*a*t)
