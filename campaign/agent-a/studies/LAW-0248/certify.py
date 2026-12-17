"""Late bound conditional on the 1 GeV box. The numerical trajectory to the box is not enclosed."""
from flint import arb as A,ctx
from z3 import Reals,Solver,Or
from flow import bath
import numpy as np
def check(name,*a,expected='unsat'):
    s=Solver()
    s.set(timeout=10000)
    s.add(*a)
    r=str(s.check())
    print(name,r)
    assert r==expected
    if r=='sat': print(s.model())
u,L,F,h,b,q,v,P,G,B,Y=Reals('u L F h b q v P G B Y')
cap=[u>0,u<=.00001,b>=0,b<=u*u,L>=0,L<=.001,F>=0,F<=b]
H=2*(u+L)
check('constraint root',*cap,(1-L)*H*H-H*L<=b+(L+F)**2/4)
check('rough norm',*cap,h>=0,h<=H,3*h/2+L/2+3*F/4>=.01)
check('improve L',*cap,.99*L*L<=4*u*u,L>=2.03*u)
check('slope budget',*cap,L<=2.03*u,h<=H,3*(h+L+F)>25*u)
check('source budget',*cap,h<=H,2+3*h+.75*L+1.5*F>=2.2*.99)
check('bootstrap',*cap,q<=u,q+40*u*u>=2*u)
check('no density rescue',q>=6e6,L>=.999,q*L*L<5900000)
check('trace sign not universal',P>=0,L>=0,4*P-2*L<0,P+L==1,expected='sat')
check('autonomous null',q==0,v==0,b==0,Y==4*u*u,h==u,
      Or(3*u*u*q*(1-q*q)-(3*h+G*q*q)*v!=0,4*u*u-Y!=0,(1+Y)*h*h!=u*u+Y*Y/4))
check('rate isocurvature',q>=27,B>=0,B<.998,B*(1+q*q)==q*q)
check('entropy loss',G>=0,4*G*v*v<0)
for prec in [128,192]:
    ctx.prec=prec
    S=A('2.24e-7')
    Q=A('2.71e-8')
    err=40*S*S/Q
    assert err<A('.000075')
    mu=A('197.3269804')/5
    freq=A(5)/A('4.135667696')
    assert 39<mu<40 and A('1.208')<freq<A('1.210')
    print(prec,'error cap, range um, frequency THz',err,mu,freq)
# Enclose the actual binary64 trace spline on every segment below 1.01 GeV.
# Convert power coefficients to Bernstein controls in t=(rho-left)/width.
trace,_,energy,_=bath()
def exact(x):
    n,d=float(x).as_integer_ratio()
    return A(n)/d
for i in range(np.searchsorted(trace.x,energy(1.01))):
    x,y=map(exact,trace.x[i:i+2])
    D=y-x
    a,b,c,d=map(exact,trace.c[:,i])
    fp=[c,c+b*D,c+2*b*D+3*a*D*D]
    controls=[d,d+c*D/3,d+(2*c+b*D)*D/3,d+D*(c+D*(b+D*a))]
    # Roundoff at the exactly radiation tail may violate positivity. Bound absolute value.
    assert all(abs(v)<x for v in controls)
    assert all(-2<v<1 for v in fp)
print('certified |F|<b and -2<dF/db<1 for',i+1,'cold spline segments')
