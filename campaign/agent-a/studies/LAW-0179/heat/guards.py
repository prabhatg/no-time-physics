"""Exact guards for the boundary. The Gaussian spectrum is computed separately."""
from z3 import SolverFor, Reals, RealVal, unsat, sat
import sympy as sp
def verify(name,system,want=unsat):
    s=SolverFor('QF_NRA')
    s.add(*system)
    v=s.check()
    assert v==want
    print(name,v)
a,b,c,d,D,H,w,x,y,z=Reals('a b c d D H w x y z')
verify('W missing when C too negative',[c<=-2,w==2+12*c,w>=-4])
verify('density at most one fails D0 and D2',[0<d,d<=1,D>=.99,H<=.505,D**2<=H*d])
verify('density floor',[0<d,d<1.94,D>=.99,H<=.505,D**2<=H*d])
verify('two slots pass necessary D0 and D2 guard',[d==2,D==1,H==.5,D**2<=H*d],sat)
verify('flux improvement positive',[x>0,x<=12,y>0,(1+x/16)**2*y<=y])
verify('canonical multiplier',[0<=x,x<=12,1-x/16<.25])
verify('coarse commutator',[x*x<=1,y*y<=1,w==sum((4+i*2*x+j*2*y)*(1-(6+i*2*x+j*2*y)/16) for i in (-1,1) for j in (-1,1))/16,
                          16*w!=10-x*x-y*y])
verify('canonical coarse basis',[w==10-x*x-y*y,x*x<=1,y*y<=1,w<8])
verify('uncertainty retained',[a>0,b>0,z>0,a*b>=z*z/4,w*z*z==a*b,w<.25])
verify('balanced multiplicity',[x>0,a==x*b,c==d*x,a*d!=c*b])
# A concrete gauge-projection witness for the check which failed in the first implementation.
Z=[-1,sp.I,1]
R=sp.zeros(12,3)
for d in range(3):
    i,j=(d+1)%3,(d+2)%3
    R[4*d,i]=1
    R[4*d+1,j]=Z[i]
    R[4*d+2,i]=-Z[j]
    R[4*d+3,j]=-1
C=sp.diag(*[sp.Matrix([[1,0,-1,0],[0,1,0,-1],[1,-1,1,-1]]).T*sp.diag(1/sp.sqrt(2),1/sp.sqrt(2),sp.Rational(1,2))]*3)
F=R.H*C
curl=sp.diag(*[sp.ones(1,4)]*3)*R
Linv=sp.diag(*([sp.Rational(1,2),sp.Rational(1,2),sp.Rational(1,4)]*3))
g=sp.Matrix([t-1 for t in Z])
u=Linv*F.H*g
G=(F*F.H)/4
rem=(F*Linv.inv()*u*u.H*Linv*F.H/(4*(u.H*u)[0])).applyfunc(sp.simplify)
assert (G*g-g).applyfunc(sp.simplify).is_zero_matrix
assert (curl*rem).applyfunc(sp.simplify).is_zero_matrix
right=(rem*curl.H).applyfunc(sp.simplify)
print('original right-side residual',right)
assert not right.is_zero_matrix
