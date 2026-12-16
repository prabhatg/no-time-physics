import sympy as s
from sympy.physics.matrices import mgamma
import z3
a,b,u,v,t,k=z3.Reals("a b u v t k")
def no(name,*conds):
 h=z3.SolverFor("QF_NRA");h.add(*conds);assert h.check()==z3.unsat;print(name,'unsat')
no("spin obstruction",a!=b,t!=0,v!=0,u+t*a*v==u+t*b*v)
no("resolvent",a>0,b>=0,t>0,b<a,1/(a-b)-1/a-b/a**2!=b*b/(a*a*(a-b)))
no("angular",t>=0,v>=0,v*v<=t,(t+2)**2<=4*v*v)
no("gapped",t>=4,k>0,k<4,t<=k)
I=s.eye(4);G=[mgamma(i) for i in range(4)]
p,x,y,z=G;P=(I+p)/2
T=(I+p)*mgamma(5)
X,Y,Z,U,R=s.symbols('X Y Z U R')
l=p*U-x*X-y*Y-z*Z
q=z
S=-(I+q)/2
L=I+p-l;M=I+q-l;N=I-p-l
def contr(A):
 return sum((g*A*g*(1 if i==0 else -1) for i,g in enumerate(G)),s.zeros(4))
def tree(A):return (A*T).trace()
def ratio(A):return s.expand(tree(A)/tree(y*S*x))
def spin(A):return (A*P).trace()/2
def projected(A):
 A=s.expand(A)
 A=(A+A.subs({X:Y,Y:X},simultaneous=True))/2
 assert not any(j>0 for i,j in s.Poly(A,X,Y).monoms() if i)
 return s.factor(A.subs({Y:0}).subs(X**2,R+U**2-Z**2))
if __name__=='__main__':
 print('tree',tree(y*S*x))
 for name,e in [
 ('self',ratio(y*S*contr(M)*S*x)),('mass',ratio(y*S*S*x)*spin(contr(L))),('Z2',-spin(contr(L*p*L))),
 ('vert',ratio(y*S*contr(M*x*L))),('vert2',ratio(contr(N*y*M)*S*x)),('ladder',ratio(contr(N*y*M*x*L)))]:
  print(name,projected(e))
 A=-R-2*U;B=-R+2*U;C=-R-2-2*Z
 a=-4/C+2*(U+1)/A+2*(R+2*U**2+2*U-2)/A**2+2*(U**2-2*U-Z**2)/(A*C)+2*(U**2+2*U-Z**2)/(B*C)+4*(R*Z+R+2*U**2+2)/(A*B*C)
 e=s.factor((a+a.subs(U,-U))/2)
 print('sum',e)
 print('azimuth',s.apart(e,Z))
 # Independent longitudinal Ward contraction
 def ward(O):return l*O*l
 H=ratio(y*S*ward(M)*S*x)/C-ratio(y*S*S*x)*spin(ward(L))/A-spin(ward(L*p*L))/A**2+ratio(y*S*ward(M*x*L))/(A*C)+ratio(ward(N*y*M)*S*x)/(B*C)+ratio(ward(N*y*M*x*L))/(A*B*C)
 w=s.factor(s.expand(H).subs(X**2,R+U**2-Z**2-Y**2))
 print('longitudinal',s.factor((w+w.subs(U,-U))/2))
 assert s.factor((w+w.subs(U,-U))/2)==0
