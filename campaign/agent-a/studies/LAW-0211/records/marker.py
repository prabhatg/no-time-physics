from z3 import SolverFor,Reals,unsat
import sympy as S
u,v,x,y,w,a,b,r=Reals('u v x y w a b r')
def check(label,*args):
 q=SolverFor('QF_NRA')
 q.add(*args)
 assert q.check()==unsat
 print(label,'unsat')
# true parity, independent phase flip, conditional XOR
check('independent erasure',a==(1-v)*(1+x)/2,b==v*(1-u)*(1-x)/2,
      r==u*v*(1+x)/2,a+b+r!=(1+x*(1-2*v*(1-u)))/2)
check('missing phase coherence',x*x+y*y==1,w>0,w<=1,
      4*a==3*w*x,4*b==w*x,a-b!=w*x/2)
# Paired labels h+,h- and swap projections
a,b=S.symbols('a b', real=True)
hp=S.Matrix([S.sqrt(3)/2,S.Rational(1,2)])
hm=S.Matrix([S.sqrt(3)/2,-S.Rational(1,2)])
assert (hp.T*hm)[0]==S.Rational(1,2)
X=S.Matrix([[0,1],[1,0]])
Z=S.diag(1,-1)
psi=S.Matrix.vstack(hp*S.exp(S.I*a),hm*S.exp(S.I*b))/S.sqrt(2)
for obs,val in [(S.eye(2),S.Rational(1,2)),(Z,1)]:
 z=(psi.conjugate().T*S.kronecker_product(X,obs)*psi)[0]
 assert S.simplify(z.expand(complex=True)-val*S.cos(a-b))==0
print('traced and XOR-corrected overlap exact')
