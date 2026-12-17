from z3 import *
from itertools import product
import sympy as sp
from flint import arb as A,ctx
ctx.prec=128
def check(name,*args,want=unsat):
 s=Solver()
 s.add(*args)
 assert s.check()==want
 print(name,want)
a,b,c,d,e,f,g,h=Reals('a b c d e f g h')
check('odd norm',a>=0,b>=0,c>=0,a*b>=c*c,(a+b)<2*c)
check('endpoint optimum',100*a<=1,100*a>=-1,99*(1+a)>101*(1-a))
check('ratio',100*b==1,100*a<=1,100*a>=-1,(1+a)**2*(1-b)**2>(1+b)**2*(1-a)**2)
check('witness projection',a>0,b>0,c>0,c*d==b,b-d*c!=0)
check('gradient energy',a>0,b>0,c>0,c*d==b,-a-2*d*b+d*d*c>=0)
check('endpoint estimate',a>=1,b>=0,b<=a/100,c>=a-b,199*c<99*(1+c))
check('halfspace',a>=1,b>0,b<=a,b*b<a*a,a*a-b*b<=0)
check('heavy corners',a>=2,b>=0,c>=0,b*b>=((a-1)*c)**2,b<c)
check('no nonzero common mass',a!=0,2*a==0)
check('zero coupling',a==1,b==0,c==0,c*(a-b)==0,want=sat)
for n in (4,8,16,32,48):
 u=[Real('u'+str(j)) for j in range(n)]
 v=[Real('v'+str(j)) for j in range(n)]
 check('connectivity '+str(n),*[x==y for x,y in zip(u,v)],*[x==y for x,y in zip(u[1:],v)],u[0]!=v[-1])
 p=A.pi()
 a0=p/8
 coarse=(A(99)/199)/(a0*A(n*(n-1)).sqrt())
 kk=2*(p/(2*n)).sin()/a0
 assert coarse>A('.0025') and kk>coarse
 print('rms lower and KK',n,int((coarse*10**8).floor().unique_fmpz()),int((kk*10**8).floor().unique_fmpz()))
w=sp.symbols('w',real=True)
i=sp.I
paulis=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-i],[i,0]]),sp.diag(1,-1)]
gammas=[sp.kronecker_product(paulis[2],g) for g in paulis]
gammas.append(sp.kronecker_product(paulis[0],sp.eye(2)))
parts=[sp.eye(4)]
for x in gammas:parts.extend([y*x for y in parts])
assert len(parts)==16
assert sp.Matrix([list(x) for x in parts]).rank()==16
for n in [2,3,4]:
 D=w*sp.eye(n)
 for j in range(n-1):D[j,j+1]=-1
 assert D.det()==w**n
 R=sp.eye(n)[::-1,:]
 assert R*D*R==D.T
 s=sum((g*k for k,g in zip(sp.symbols('p:3'),paulis)),sp.zeros(2))
 H=sp.kronecker_product(sp.diag(1,-1),s,sp.eye(n))+sp.kronecker_product(sp.Matrix([[0,0],[1,0]]),sp.eye(2),D)+sp.kronecker_product(sp.Matrix([[0,1],[0,0]]),sp.eye(2),D.T)
 assert (H*H-sp.diag(sp.kronecker_product(sp.eye(2),D.T*D),sp.kronecker_product(sp.eye(2),D*D.T))-sum(k**2 for k in sp.symbols('p:3'))*sp.eye(4*n)).applyfunc(sp.expand)==sp.zeros(4*n)
print('Clifford span 16, exact Hamiltonian squares N 2 3 4')
for s in product([0,1],repeat=3):
 b=1+4*sum(s)
 print('corner',*s,'2b',b,'orientation',(-1)**sum(s))
 assert (b==1)==(sum(s)==0)
y=[1,-4,2,-3,6,0];dim=[6,3,3,2,1,1]
for n in (1,2,3,4):
 for sign in [1,-1]:
  assert n*(2-1-1)==0 and 4*n%2==0
  assert 2*y[0]+y[1]+y[2]==3*y[0]+y[3]==0
  assert all(sum(d*n*(sign*q)**r for d,q in zip(dim,y))==0 for r in (1,3))
 assert not any(x*y and x+y==0 for x,y in product(y,repeat=2))
 print('anomaly control',n,'mirror charged masses forbidden by U1')
