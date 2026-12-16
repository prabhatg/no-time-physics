from z3 import *
import sympy as s
a,b,x,t,y,z,Q,C,G,H,l,d,w,u,v,f,p,m=Reals('a b x t y z Q C G H l d w u v f p m')
def chk(label,*conds):
 q=SolverFor("QF_NRA");q.add(*conds);assert q.check()==unsat
 print(label,"unsat")
chk('rank one cannot induce two kinetic directions',a>0,b>0,a==p*u*u,b==p*v*v,p*u*v==0)
chk('no shared momentum',a>0,b>0,101*a<99*b,100*x<=101*a,100*x>=99*b)
chk('normalized residues',Q>0,C>0,x>0,x*(1+C*Q)<=1,1/(Q*x)-C<1/Q)
chk('source freedom',C>0,l!=0,C*l*l<=0)
chk('same diagonal iff contact restored',C>0,G==H-C,G+l*l*C==H,l*l!=1)
chk('increasing centroid',t>0,Q>0,t*t/(Q+t)<=0)
chk('energy gate',C>=0,101*C<1,(1-C)*x<=1,x*100>101)
chk('cutoff invariance',G!=H,-1/(G-H)!=-1/((G+d)-(H+d)))
chk('relative second pole bound',a>0,x>=0,b>0,x*b<=a,b*x>2*a)
chk('spectral tail dominance',Q>0,t>=Q,x>0,y>0,x*x*t==1,y*y*Q==1,x>y)
chk('eikonal lower',x>=0,x**2>1+x+x*x/2+x*x*x/6)
q,t,a,b,r,l,g,x,y,c=s.symbols('q t a b r l g x y c')
def check(*A):
 for i in A:assert s.cancel(i)==0
check(t*t/(q+t)-t+q*t/(q+t),(1-q*x*c)**2/(q*x)+c*(1-q*x*c)-1/(q*x)+c)
for n in [2,4,7]:
 W=[s.Rational(i+1,n*(n+1)//2) for i in range(n)]
 T=[s.Rational((i+1)**2) for i in range(n)]
 Z=sum(w*t for w,t in zip(W,T))
 P=s.Matrix([w*t/Z for w,t in zip(W,T)])
 K=s.diag(*[w*(q+t) for w,t in zip(W,T)])-Z*P*P.T
 X=sum(w*t/(q+t) for w,t in zip(W,T))
 D=K.inv(method='DM')
 check((P.T*D*P)[0]-1/(q*X)+1/Z,(s.Matrix(W).T*D*P)[0]-1/q,(s.Matrix(W).T*D*s.Matrix(W))[0]-1/q)
 print('exact symbolic vector systems',n)
# Boundary shell zero-range radial running jump.
check(s.diff(a/(1-a*r),r)-(a/(1-a*r))**2)
print('symbolic identities and exact contractions passed')
