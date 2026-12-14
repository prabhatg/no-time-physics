"""LAW-0161 independent scalar-kinetic and worldsheet audit."""
import sympy as s
import z3 as z
from itertools import product
u,v,k,l,b,r,n,d,t,y,g=z.Ints('u v k l b r n d t y g')
def verify(label,condition,*args):
 S=z.Solver();S.add(*args)
 status=S.check()
 print(label,status)
 assert status==condition
no,yes=z.unsat,z.sat
# Gauge charge signs independent of the actual degree.
verify('spin one active gives positive flux charge',no,d-1>=0,d<=0)
verify('recession with active extra spin one',no,d>=0,r>0,d+r==0)
verify('coordinate-only recession projected by (1,1)',no,d>=0,r>=0,d+r>0,d+r==0)
verify('ambient open end omitted',yes,r>=0,b>=0,n>=0,r-4*n==1,r+b-2*n==3,b==0)
verify('full moment quotient bounded',no,r>=0,b>=0,n>=0,r-4*n==1,r+b-2*n==3,n>1)
# BP counterexample charge check, first entries X,Y,Z,P,Q, then two Fermi constraints and middle.
ch=[(3,1,1),(2,1,0),(2,0,1),(1,-4,-2),(1,-1,-3)]
fe=[(1,-3,-3),(1,-2,-2),(2,2,0),(1,1,1),(4,0,1)]
for i,j in product([1,2],repeat=2):
 sums=[sum(m[0]*m[i]*m[j] for m in fields) for fields in [ch,fe]]
 print('BP gauge pair',i,j,sums)
 assert sums[0]==sums[1]
# s is the common rotation of hidden Sigma and hidden middle.
A,B,S,U,V=s.symbols('A B S U V')
expr=-A*S-B*(U-S)-(B-A)*S
assert s.expand(expr)==-B*U
print('hidden mixed anomaly',s.expand(expr))
for h in range(6):
 verify('uniform positive k='+str(h),yes if h<3 else no,3*(u-v)==h*u,u>0,v>0)
verify('unit weight excluded',no,u>0,n>=0,u+n==0)
verify('arbitrary integral k obstruction',no,u>0,v>0,k>=3,3*(u-v)==k*u)
verify('asymmetric B obstruction',no,u>0,k!=l,3*(u-v)==k*u,3*(u-v)==l*u)
verify('neutral hidden pole rival',yes,u>0,n<0,u+n==0)
# Levi rank requirement
verify('at most two fields',no,n>=1,n<=2,4<=2*(n-1))
verify('three fields rank permit',yes,n==3,4<=2*(n-1))
# Schur identity in the a,b coordinates
x0,x1,x2,x3,x4,x5,x6,x7=s.symbols('x0:8',real=True)
a=s.Matrix([x0+s.I*x1,x2+s.I*x3]);bvec=s.Matrix([x4+s.I*x5,x6+s.I*x7])
def norm(x):return s.expand((x.H*x)[0])
c=a+bvec.conjugate()
I=2*s.re((a.T*bvec)[0])
Z=s.Matrix([[1+I]]).row_join(c.H).col_join(c.row_join(s.eye(2)))
D=1-norm(a)-norm(bvec)
assert s.expand(Z.det()-D)==0
print('det Z',D)
v=s.Matrix([x0,x1,x2,x3,x4,x5,x6,x7])
H=-s.hessian(D,v)
Hflat=s.hessian(norm(c),v)
assert H==2*s.eye(8) and Hflat.rank()==4
print('normalized Hessian',H.eigenvals(),'omitted interference',Hflat.eigenvals())
# T variations map to minus rho times perturbation of each complex area.
rho=s.Rational(1,8);tau=s.Rational(1,9)
W=s.diag(-rho,-rho,-tau,-tau,rho*tau,rho*tau,rho*tau,rho*tau)
print('T,Delta,h Hessian eigenvalues per |f|^2', (W.T*H*W).eigenvals())
for offset in (s.Integer(0),s.Rational(1,10)):
 q=s.symbols('Delta')
 print('offset',offset,'stationary',s.solve([rho*tau*(q-offset)],q),'D at old target',1-(rho*tau*offset)**2,'D slope at old target',2*(rho*tau)**2*offset)
# Unknown deformations of the interference coefficient. Real part split by Re and Im.
lam=s.symbols('lam',real=True)
M=s.hessian(norm(c)-lam*I,v)
assert s.factor(M.det())==256*lam**4*(lam-2)**4
print('interference scaled eigenvalues',M.eigenvals())
