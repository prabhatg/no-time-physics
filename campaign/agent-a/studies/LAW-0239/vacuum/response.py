"""Exact identities and low-energy controls for a four-form volume measure."""
import sympy as s
import z3 as z
from math import pi, sqrt

q,K,L,G,mu,d,V,B,A=s.symbols('q K L G mu d V B A',positive=True)
def zero(e):
    assert s.simplify(e)==0,e
ell=K*(q-1)**2/2-L*q-G
conj=s.diff(ell,q)
zero(conj-K*(q-1)+L)
E=s.expand(q*conj-ell)
zero(E-G-K*(q*q-1)/2)
# Independent check by varying metric volume, A here denotes a fixed cell flux.
zero(s.diff(V*ell.subs(q,A/V),V)+E.subs(q,A/V))
q0=1+(mu+L)/K
E0=s.expand(E.subs(q,q0))
zero(q0.subs({mu:mu-d,L:L+d})-q0)
zero(E0.subs({mu:mu-d,L:L+d})-E0)
zero(s.diff(E0,L)-q0)
zero(E0.subs(L,L+d)-E0-d*(q0+q0.subs(L,L+d))/2)
print('fixed-flux variation, fixed-conjugate response and phase differences exact')
for shift in [s.Rational(-1,10),0,s.Rational(1,10)]:
    Q=1+shift
    rho=(Q**2-1)/2
    print('vacuum shift/K, q, E/K, R_gamma M^2/K',shift,Q,rho,float(4*rho/s.sqrt(Q)))
# B=M^2, D induced Einstein coefficient, F reference at s=1, Y additional kinetic
D,t,Y=s.symbols('D t Y',real=True)
F=B+D*t*t
Z=(B+D)*((Y-6*D)/F+3*s.diff(F,t)**2/(2*F**2))
zero(Z-(B+D)*(Y/F-6*B*D/F**2))
Z0=s.factor(Z.subs({t:1,Y:0}))
U=(B+D)**2*(G+(mu+L)*t**4-K*(t**4-1)**2/2)/F**2
flat={G:0,mu:-L,t:1}
zero(U.subs(flat))
zero(s.diff(U,t).subs(flat))
zero(s.diff(U,t,2).subs(flat)+16*K)
zero(s.diff(s.log(t*s.sqrt((B+D)/F)),t).subs(t,1)-B/(B+D))
f=B+D*s.sqrt(q)
Vq=G+(mu+L)*q-K*(q-1)**2/2
# Stationarity of Vq/f^2 means Vq'=2Vq f'/f.
station=s.diff(Vq,q)-2*Vq*s.diff(f,q)/f
zero(f**2*s.diff(Vq/f**2,q,2)+4*s.diff(f,q)*station/f
     -(-K+D*B*Vq/(2*q**s.Rational(3,2)*f**2)))
print('Einstein-frame normalization, potential and stationary curved Hessian exact')
print('Z0 and mass squared',Z0,s.factor(-16*K/Z0))
rho=s.Symbol('rho')
dustq=1+rho/(4*K)
Ed=dustq*rho-K*(dustq-1)**2/2
Pd=K*(dustq-1)**2/2
zero(s.diff(Pd,rho)/s.diff(Ed,rho)-rho/(16*K+7*rho))
print('cold derivative ratio exact')
x,w,xi,R=s.symbols('x w xi R',positive=True)
P=x+(xi-s.Rational(1,6))*R
W=P**2*(s.log(P/w)-s.Rational(3,2))/(64*s.pi**2)
Dloop=-2*s.diff(W,R).subs(R,0)
zero(Dloop-(xi-s.Rational(1,6))*x*(1-s.log(x/w))/(16*s.pi**2))
zero(Dloop.subs({xi:0,w:x})+x/(96*s.pi**2))
zero(Dloop.subs(xi,s.Rational(1,6)))
print('one-loop R coefficient and conformal zero exact')
for m in [.1,1,10,100,1000]:
    b=1.e12
    a=-m*m/(96*pi*pi)
    pole=sqrt(8*(b+a)/(3*b*abs(a)))
    print('mass, pole scale, pole/mass, pole < min(mass,1)',m,'%.8g'%pole,'%.8g'%(pole/m),pole<min(m,1))

q,r,B,D,K,e,z0,m,u,L,d,C,P,X=z.Reals('q r B D K e z0 m u L d C P X')
def check(label,*claims,expect=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*claims)
    res=solver.check()
    print(label,res)
    assert res==expect
base=[K>0,q>0,r>0,K*(q-1)==u+L,K*(r-1)==u+L+d]
check('fixed conjugate strictly increasing vacuum energy',*base,d>0,K*(r*r-q*q)<=0)
check('relabelled conjugate preserves positive q',K>0,K*(q-1)==u+L,K*(r-1)==u-d+L+d,q!=r)
check('flat sector need not be selected',*base,K==1,u==0,L==0,d==.1,K*(r*r-1)==.21,expect=z.sat)
check('independent vacuum obstruction at q=1',K>0,C>0,q==1,C+K*(q*q-1)/2==0)
dyn=[B>0,B+D>0,K>0,z0*(B+D)==-6*B*D]
check('positive D excludes positive scalar normalization',*dyn,D>0,z0>=0)
check('negative D excludes nonnegative mass squared',*dyn,D<0,m*z0==-16*K,m>=0)
check('kinetic counterterm alone cannot stabilize',K>0,z0>0,m*z0==-16*K,m>=0)
check('positive curvature cannot repair healthy D sign',K>0,B>0,D<0,e>=0,X>0,-K*X+D*B*e>=0)
check('sign flip opens stable flat scalar',K==-1,B==2,D==-1,z0*(B+D)==-6*B*D,m*z0==-16*K,z0>0,m>0,expect=z.sat)
check('negative K excludes positive dilute dust speed squared',K<0,P>0,16*K+7*P<0,X*(16*K+7*P)==P,X>=0)
check('large negative D puts tachyon in nominal band',*dyn,K==1,B==100,D==-10,m*z0==-16*K,m<0,m>-1,expect=z.sat)

# New Jordan action. B=M^2, a=m^2, H=Lambda+lambda, J=Box(R).
B,a,phi,H,R,J,G,D=s.symbols('B a phi H R J G D')
pot=3*B*a*(phi-1)**2/4+H+G*phi**2
constraint=2*s.diff(pot,phi)/B
zero(constraint-3*a*(phi-1)-4*G*phi/B)
trace=(B*phi+D)*R-4*pot
zero(trace.subs({G:0,phi:1+R/(3*a)})-B*J/a-((B+D)*R-B*J/a-4*H))
zero(trace.subs({D:0,R:constraint})-3*B*a*(phi-1)+4*H)
zero((B*phi*R/2-pot).subs({G:0,phi:1+R/(3*a)})-(B*R/2+B*R**2/(12*a)-H))
print('Jordan repair trace, G term and R^2 reduction exact')
b,a,d,p=z.Reals('b a d p')
check('Jordan positive total Einstein coefficient implies positive pole',b>0,b+d>0,a>0,b*p==a*(b+d),p<=0)
