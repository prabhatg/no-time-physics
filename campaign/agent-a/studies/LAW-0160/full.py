"""Biquadratic exclusion, modular Bezout certificates and moving extension control."""
import sympy as s,re
from flint import nmod_poly as Poly
f=open('Separable.lean','w')
print('import Std\nnamespace Smooth\nset_option maxHeartbeats 3000000',file=f)
for row,trial in zip(open('score.log'),open('tuning.log'),strict=True):
 p,k,*_=row.split()
 p=int(p)
 A=list(map(int,row.split('ascending')[1].split('A(')[0].split()))
 L,Q=[list(map(int,re.findall(r'\d+',part.replace('x^2','x'))))[::-1] for part in trial.split(' L ')[1].split(' gcd')[0].split(' Q ')]
 for j,coeff in enumerate([[A,L,Q],list(zip(A,L,Q))]):
  a,b,c=[Poly(list(u),p) for u in coeff]
  D=b*b-4*a*c; t=D.derivative()
  G,U,V=D.xgcd(t)
  print(p,k,j,'D',D,'gcd',G,'Bezout',U,V)
  assert D.degree()==4 and G==1
  claims=[f'({int(D[4])}:Int)%{p}≠0']
  for i in range(7):
   terms=lambda x,y:[f'{int(x[l])}*{int(y[i-l])}' for l in range(i+1)]
   dot=lambda x,y:'+ '.join(terms(x,y))
   claims.append(f'(({dot(U,D)}+{dot(V,t)}):Int)%{p}={int(i==0)}')
   if i<=4:claims.append(f'(({dot(b,b)})-4*({dot(a,c)}):Int)%{p}={int(D[i])}')
   if i<=3:claims.append(f'({i+1}*{int(D[i+1])}:Int)%{p}={int(t[i])}')
  name=f'bezout{p}_{k}_{j}'
  print(f'theorem {name} : '+ ' ∧ '.join(claims)+' := by decide +kernel\n#print axioms '+name,file=f)
print('end Smooth',file=f)
from ast import literal_eval
M=s.Matrix([literal_eval(r) for r in open('geometry/deck.log').readlines()[1:10]])
a,b,t=s.symbols('a b t')
E=s.eye(9);e=E[:,3]+t*E[:,5]
eta=E[:,1]*a+E[:,3]*b
N=M+eta*(E[:,5].T-t*E[:,3].T)
assert N*e==s.zeros(9,1)
assert N*E[:,3]==-t*eta
B=s.diag(*[(-1)**(k+l) for k in range(3) for l in range(3)])
assert B*N==N*B
assert M.rank()==6 and N.subs({a:1,b:0,t:1}).rank()==7
print('extension transport',list(e),'former obstruction',list(N*E[:,3]))
print('rank at sample',N.subs({a:1,b:0,t:1}).rank())
