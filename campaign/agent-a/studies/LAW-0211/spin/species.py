import z3 as z
p,q,k,a,b,m,e,f,c=z.Reals("p q k a b m e f c")
def check(label,*s):
    solver=z.SolverFor('QF_NRA'); solver.add(*s);assert solver.check()==z.unsat
    print(label,"unsat")
check("transverse",k==p*p+q*q-2*p*q*c,k*(p*p+q*q+2*p*q*c)-(p*p-q*q)**2!=4*p*p*q*q*(1-c*c))
check("positive transfer",p>0,q>0,c>=-1,p*p+q*q-2*p*q*c>(p+q)**2)
check("energy on shell",k>0,p>=k,m>=0,e*e==p*p+m*m,e*e*k*k>p*p*(k*k+m*m))
check("rival",e>0,f>0,4*e*f>(e+f)**2)
check("static projection",a>0,b>0,k>=0,k<=1,1+b*k>1+b)
check("angular",c>=-1,2*p*q*(1-c*c)>(1+c)*(p*p+q*q-2*p*q*c))
from model import *
M,g,R,C0,W,m0,m1=inputs()
assert all(r[1]<33 for r in R)
assert 99/C0<33
A1=2/(pi/2+2/pi)
f=3/A(2)+2/pi**2
G=alpha*W
pr("alphaW, Brown one and two, transverse",G,A1,2*A1,4/(pi*f))
pr("one-body and two-body ratios, density margin",G/A1,G/(2*A1),1-G/(2*A1))
pr("minimum eta Brown one and two, Dirac endpoint, transverse",alpha/A1,alpha/(2*A1),alpha,pi*alpha*f/4)
mass=8 # upper bound on squared scalar mass in the table
K=A(100)
for L,w in [(12,W),(24,A(100)),(1800,A(1))]:
    # U bounds the comparison Yukawa mass squared. Direct eta=.01 uses 99/C0<33.
    U=0 if L==1800 else 33
    low=alpha*w*L/(4*pi*(1+mass/(K*K))*(1+U/(4*K*K)))
    assert low>1
    pr('scalar ratio lower '+str(L),low)
zeta=A(16)
theta=pi-2*(1/zeta.sqrt()).atan()
cap=alpha*W*pi/4*2*(1-theta*theta/(pi*pi))
assert cap<1
pr('rival upper, eta=.01 single prefactor upper',cap,alpha*100*pi*f/4)
pr("distinguished surrogate and margin",G/2,1-G/2)
assert G/2<1<G
