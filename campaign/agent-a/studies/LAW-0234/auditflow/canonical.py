from z3 import *
def verify(label,formula,outcome=unsat):
    solver=SolverFor('QF_NRA')
    solver.add(*formula)
    result=solver.check()
    assert result==outcome
    print(label,result)
# H=(a p² + 2 b p x + c x²)/2, F2=xP+f(t)P²/2. Q=x+fP
a,b,c,f,s,Q,P,x,z=Reals('a b c f s Q P x z')
af=a-2*b*f+c*f**2+s
bf=b-c*f
verify('transformed quadratic',[x==Q-f*P,
    a*P**2+2*b*P*x+c*x**2+s*P**2!=af*P**2+2*bf*P*Q+c*Q**2])
verify('transformed physical velocity',[x==Q-f*P,
    af*P+bf*Q-s*P+f*(bf*P+c*Q)!=a*P+b*x])
verify('target Hessian arbitrary at center',[f==0,s==z-a,af!=z])
verify('nonsingular point transformation preserves sign',[a<0,z!=0,z*z*a>=0])
# Stable transfer, apparent sign crossing
t=Real('t')
f=-2*t*(1-t*t)**2
s=-2*(1-t*t)*(1-5*t*t)
verify('unchanged boundary map',[Or(t==1,t==-1),Or(f!=0,s!=0)])
verify('negative transformed momentum coefficient',[t>0,t<1,1+f*f+s<0],sat)
verify('positive transformed coefficient',[t>0,t<1,1+f*f+s>0],sat)
j,w,g,d,y,h=Reals('j w g d y h')
verify('lapse cancellation',[j*y==y*(6*y-3)+2*d, d==x+3*y*(y-1),
    j*y*(w-1)==g*x-4*d,2*h==(g-2)*x,j*y*w!=3*y+2*h])
# H=t p²/2+ b x p. Transfer diagonal entries exp(±b Δt) and upper shear r.
r,e,f=Reals('r e f')
verify('unit symplectic area and large physical gain',[e*f==1,e>1000,r==5],sat)
verify('zero momentum is invariant',[P==0,-b*P!=0])
