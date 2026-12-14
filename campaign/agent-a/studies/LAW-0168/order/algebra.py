"""Exact cross-checks using cleared identities and explicit counterexamples."""
import z3 as z
from sympy import symbols,diff,cancel,integrate,factor,Rational
l,m,p,A,B,x=symbols('l m p A B x')
C=(3*l*m-2*(l+m)*p+p*p)*p*p/(l*m-p*p)
area=((B-1)/B+(A-1)/A)/(2*(A*B-1))
I=Rational(1,4)-1/(6*A)-1/(6*B)+area/3
assert cancel(12*p*p*I.subs({A:l/p,B:m/p})-C)==0
dp=2*p*(l-p)*(m-p)*(3*l*m-p*p)/(l*m-p*p)**2
dl=2*p**3*(m-p)**2/(l*m-p*p)**2
assert cancel(diff(C,p)-dp)==cancel(diff(C,l)-dl)==0
print('3+1 derivative identities and lens integral OK')
a0=1/(1+x)
a1=a0+x*x*(1-x)*(x-Rational(3,5))/8
assert integrate(a1-a0,(x,0,1))==0
for a in (a0,a1):
 H=cancel(-diff(a,x)/a**2)
 assert a.subs(x,0)==H.subs(x,0)==1 and a.subs(x,1)==Rational(1,2)
 print('H0 and redshift, AP at z=1',1,1,H.subs(x,1))
L,M,P,Q,X,Y,T,R,S,Z,U,V=z.Reals('L M P Q X Y T R S Z U V')
def prove(name,goal,*hs):
 s=z.SolverFor('QF_NRA')
 s.add(*hs,z.Not(goal))
 assert s.check()==z.unsat
 print(name,'unsat')
prove('null product',P*((X-U)*(V-Y))==(L-P)*(M-P),L==X*Y,M==U*V,P==U*Y)
prove('lens derivative sign',3*L*M-P*P>0,L>P,M>P,P>0)
prove('distance decreasing',(L-P)*(M-P)*Q>(L-Q)*(M-Q)*P,0<P,P<Q,Q<L,Q<M)
prove('overlap antiderivative denominator',L*M-P*P>0,0<P,P<L,P<M)
prove('intersection cut',X>=0, X*(L*M-1)==L-1,L>1,M>1)
prove('tip swap symmetry',P*(3*L*M-2*(L+M)*P+P*P)==P*(3*M*L-2*(M+L)*P+P*P))
prove('same finite 2+1 order',z.And(X*X<1,Y*Y<1,(Y-X)**2>0),
      X==0,Y>0,Y<1)
prove('equal anchor calibration, distinct transverse gap', (Y-X)**2!=(T-X)**2,
      X==0,Y*2==1,T*4==3)
prove('expanding second scale factor',
      (2*X*(1-X)*(X-z.RealVal('0.6'))-X*X*(X-z.RealVal('0.6'))+X*X*(1-X))*(1+X)**2 < 8, X>=0, X<=1)
prove('common spatial marks fail local identity',Q*R!=R,R>0,Q==0)
prove('discrete local mark variance',X+Y-2*P==(X-P)+(Y-P))
