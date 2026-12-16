"""Elementwise Ward tests in independent real indeterminates."""
import z3 as z

def unsat(name,claim):
 s=z.SolverFor("QF_NRA")
 s.add(z.Not(claim))
 assert s.check()==z.unsat,name
 print(name,'unsat counterexample')
a,b,d,m,t=z.Reals('a b d m t')
unsat('unit ceiling on two signs',z.Implies(z.And(1+d<=1,1-d<=1),d==0))
unsat('tolerance',z.Implies(z.And(t>=0,1+d<=(1+t)**2,1-d<=(1+t)**2),z.And(d<=2*t+t*t,-d<=2*t+t*t)))
p=z.Reals('p0 p1 p2 p3')
r=z.Reals('r0 r1 r2 r3')
k=[y-x for x,y in zip(p,r)]
eta=[1,-1,-1,-1]
# Single matrix element a=I_ij, b=C_ij, m=(M²)_ij.
g=[a,-b,-b,-b]
def prod(x,y,c=g):
 return sum(i*j*l for i,j,l in zip(x,y,c))
def D(x):return prod(x,x)-m
def G(x,y,i):return g[i]*(x[i]+y[i])
def T(i,j):return g[i]*(p[i]*r[j]+r[i]*p[j])-int(i==j)*(prod(p,r)-m)
def imp(i,j):return eta[i]*k[i]*k[j]-int(i==j)*prod(k,k,eta)
unsat('probe current',sum(k[i]*G(p,r,i) for i in range(4))==D(r)-D(p))
unsat('symmetric stress for arbitrary p,r requires C=I',
 z.Implies(z.And(p[0]==1,p[1]==0,r[0]==0,r[1]==1,T(0,1)==-T(1,0)),a==b))
for i in range(4):
 unsat(f'contact {i}',G(r,r,i)-G(p,p,i)==2*k[i]*g[i])
 unsat(f'translation Ward {i}',sum(k[j]*T(j,i) for j in range(4))==D(r)*p[i]-D(p)*r[i])
 unsat(f'curvature kernel {i}',sum(k[j]*imp(j,i) for j in range(4))==0)
 for j in range(i):
  unsat(f'Lorentz symmetry {i}{j}',z.Implies(a==b,eta[i]*T(i,j)==eta[j]*T(j,i)))
  unsat(f'improvement symmetry {i}{j}',eta[i]*imp(i,j)==eta[j]*imp(j,i))
for tag in (150,199):
 # Elastic Breit reading, covariant components, transfer magnitude one.
 env=[a==1,b==1,m*10000==tag**2,p[0]==r[0],4*p[0]**2==4*m+1,
      2*p[1]==-1,2*r[1]==1,p[2]==0,p[3]==0,r[2]==0,r[3]==0]
 s=z.SolverFor('QF_NRA')
 s.add(*env)
 assert s.check()==z.sat
 unsat(f'Breit {tag}',z.Implies(z.And(*env),
  z.And(D(r)==0,D(p)==0,T(0,0)==2*m,imp(0,0)==1,100*imp(0,0)>8*T(0,0))))
# Translation Ward term from a symmetrized first derivative, componentwise
# in a fixed ordered pair of internal indices.
l=z.Reals('l0 l1 l2 l3')
def lin(x):return sum(v*w for v,w in zip(l,x))
for i in range(4):
 t=sum(k[j]*(l[j]*(p[i]+r[i])-int(j==i)*(lin(p)+lin(r))) for j in range(4))
 unsat(f'derivative Ward {i}',t==2*(lin(r)*p[i]-lin(p)*r[i]))
unsat('derivative current',lin(k)==lin(r)-lin(p))
unsat('triplet floor',a*a+z.RealVal('9/4')-a/64>2)
unsat('triplet denominator correction',z.Implies(z.And(a>0,b>0,m>0,d*m*m==b*a*a),d>0))
# Photon vertex with incoming covectors p and r. Overall coefficient removed.
def W(i,j):
 return int(i==j)*eta[i]*prod(p,r,eta)-eta[i]*r[i]*eta[j]*p[j]
for i in range(4):
 unsat(f'left photon {i}',sum(p[j]*W(j,i) for j in range(4))==0)
 unsat(f'right photon {i}',sum(r[j]*W(i,j) for j in range(4))==0)
mass=z.RealVal('199/100')
shift=z.RealVal('1/512')
unsat('shallow 4.9 to 5 percent',z.And(
 (mass+z.RealVal('49/100000'))**2<mass**2+shift,
 (mass+z.RealVal('5/10000'))**2>mass**2+shift))
# Radial group derivative in the triplet model. Let b=<J>, m=<M²>.
unsat('group budget',z.Implies(z.And(m>=z.RealVal('9/4'),64*b<=1,64*b>=-1,
   d*d==a*a+b*a+m), (2*a+b)**2<4*d*d))
