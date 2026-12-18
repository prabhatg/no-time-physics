import sympy as s
import numpy as np
import z3 as z
from math import comb
from fractions import Fraction as F
def check(name,*args,yes=False):
    solver=z.Solver()
    solver.add(*args)
    result=solver.check()
    print(name,result)
    assert result==(z.sat if yes else z.unsat)
    if yes:print(' ',sorted((str(x),str(solver.model()[x])) for x in solver.model()))
j,r,m,v,a,b=z.Ints('j r m v a b')
for h in [2,4,6]:
    check('top '+str(h),8*j==2*h,j>=0,yes=h==4)
check('one repeated class',v==2*j-2,2*a+v<=2*j,a>=2)
check('even missing',a>=0,b>=0,a+b<=2,a%2==0,b%2==0,a*b!=0)
check('odd unique',a>=0,b>=0,a+b<=2,a%2==1,b%2==1,z.Or(a!=1,b!=1))
check('volume sign parity',r%2==0,(r+v)%2==0,v%2==1)
check('chord degree',r==4,4*v+2*r==8*m,2*m-v!=2)
check('mixed placement',a>=0,b>=0,2*a+b==6,b+2*j+4*m==4,b==4,m>=0,j>=0,yes=True)
for maxm in [1,2,4]:
    check('row cap '+str(maxm),m>=0,m<=maxm,m*m>maxm*m)
x,y,p,q=s.symbols('x y p q')
def haar(poly):
    def M(i):return 0 if i%2 else comb(i,i//2)//(1+i//2)
    return s.expand(sum(c*M(i)*M(j) for (i,j),c in s.Poly(poly,x,y).terms()))
D=((p-q*x)*(p-q*y))**2
W=x+y
assert haar(D)==s.expand((p*p+q*q)**2)
assert haar(D*D.subs(q,-q))==s.expand((p**4-2*p*p*q*q+2*q**4)**2)
expr=haar(W*(5-2*W)**4*D)
print('Haar W endpoint',expr)
assert haar(W*(5+2*W)**4*D)==-expr.subs(q,-q)
assert expr.coeff(q,4)<0
u=z.Real('q_over_p')
f=s.Poly(expr.subs(p,1),q)
check('negative endpoint',sum(int(c)*(u**i if i else 1) for (i,),c in f.terms())>=0)
A,C,B,T=z.Reals('A C B T')
check('null overlap',A==0,C!=0,C*C<=A*B)
check('blind channel',A==0,C==0,B==0,C*C<=A*B,yes=True)
check('static control',A==1,B==16,C==4,C*C==A*B,yes=True)
check('opposite signs',C!=0,C+T==0,C-T==0)
check('one sign cancels',C==1,C+T==0,yes=True)
check('clock',A==3,B==10,C==6,T==5,A*B==C*T,yes=True)
check('count fixed scale',A>0,B>0,A*B==A*T,B!=T)
check('hidden edge',A==1,B==2,C==2,T==1,A*B==C*T,yes=True)
check('two-size growth fit',A+B==0,A+2*B==0,B!=0)
# Independent complex cyclic matrix test, conjugate pairs of spin eigenphases.
for N in [4,6,8,16,32]:
    count=0
    for hop in [0,.125,.5,.7,-.25,1.0]:
        older,t=2,1
        for i in range(2,N+1):older,t=t,t-hop**2*older
        for sign in [-1,1]:
            for angles in [(0,0),(.3,2.1),(.9,1.3)]:
                val=1;theory=1
                for phi in angles:
                    theory*=(t-sign*hop**N*2*np.cos(phi))**2
                    for theta in [phi,-phi]:
                        P=np.eye(N,dtype=complex,k=1)
                        P[-1,0]=sign*np.exp(1j*theta)
                        val*=np.linalg.det(np.eye(N)-hop*(P+P.conj().T))
                assert abs(val-theory)<1.e-9*max(1,abs(theory))
                count+=1
    print('ring',N,'passed',count)
for n in [4,8]:
    prob=F(1,3) if n==4 else F('0.3695018528843')
    print('rounded design input',n,'p, independent p^4',float(prob),round(float(prob**4),8))
# Reproduce the failed initial encoding: underspecified 0^0 at the origin.
bad=z.Solver()
bad.add(u==0,sum(int(c)*u**i for (i,),c in f.terms())>=0)
assert bad.check()==z.sat
print('draft encoding permits spurious origin via 0^0, fixed polynomial value',f.eval(0))
