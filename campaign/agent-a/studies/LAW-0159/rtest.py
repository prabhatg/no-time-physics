"""Unbounded charge test with explicit divisibility witnesses."""
import z3 as z
import sympy as s
n,q,k=z.Ints('n q k')
H=2-2*q
A3=12*(q-1)+6
A2=12*(q-1)+4+2*(H-1)
h=2-2*H
d=2-4*q
def impossible(msg,*extra):
 S=z.Solver()
 S.add(n>2,A3-A2==k*n,*extra)
 S.set(timeout=10000)
 r=S.check();print(msg,r);assert r==z.unsat
impossible('violates tadpole',d-2!=-k*n)
impossible('wrong h',h+2!=k*n)
impossible('Delta signed square',2*d-2+2*k*n!=2)
impossible('off diagonal identity',d+h!=0)
impossible('missing neutral or charge-four coupling',z.Or(d-2!=-k*n,h+4-2!=k*n))
# d^2 and dh operators reduce to +/- 2. Divisibility for n>2 is impossible.
for t in [2,-2,4,-4,6,-6]:
 j=z.Int('j')
 impossible('divisor '+str(t),n>abs(t),j*n==t)
print('identity check by substitution',s.expand((12*(s.Symbol('q')-1)+6)-(12*(s.Symbol('q')-1)+4+2*(1-2*s.Symbol('q')))))
D,h,U,V,C,B=s.symbols('Delta h U V C B')
for n in [4,6,8]:
 fields=(D,h,U,V)
 W=D*(U+C)+h*(V+(B if n==4 else 0))+(h*h if n==6 else 0)
 sol=s.solve([W]+[W.diff(i) for i in fields],fields,dict=True)
 assert sol==[{D:0,h:0,U:-C,V:-B if n==4 else 0}]
 assert s.hessian(W,fields).det()==1
 print('class representative',n,W,sol,'det=1')
