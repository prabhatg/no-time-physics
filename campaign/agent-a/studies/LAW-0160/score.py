"""Reconstruct all three slope polynomials and make independent arithmetic proof data."""
from itertools import product
import re,sympy as s
logs={}
for p,side in product([10009,10039],'xy'):
 for l in open(side+str(p)+'.log'):
  if not l.startswith('row'):continue
  _,pr,ax,k,t,*a=l.split()
  assert int(pr)==p and ax==side
  logs[p,side,k,int(t)]=list(map(int,a))
assert len(logs)==64
lean=open('Residue.lean','w')
print('import Std\nnamespace Pole\nset_option maxHeartbeats 4000000',file=lean)
def cert(name,claims):
 print(f"theorem {name} : "+' ∧ '.join(claims)+' := by decide +kernel',file=lean)
 print('#print axioms '+name,file=lean)
W=s.Matrix([[1,t*t,t**4] for t in range(1,4)])
for line in open('tuning.log'):
 p,i,j,k,a,b,c,d,e,f=map(int,re.findall(r'\d+',line.split(' gcd')[0].replace('x^2','x')))
 key=f'{i}{j}{k}'
 rows=[]
 for t in (1,2,3,4):
  x,y=[logs[p,o,key,t] for o in 'xy']
  assert x[4:]==y[4:] and all(x[i]!=y[i] for i in (0,2,3))
  claims=[]
  for row in [x,y]:
   g,u,_,_,r,l,q=row
   claims.append(f'({g}-6*{u}:Int)%{p}={r}')
  assert (a*t**4+b*t**2+c+l)%p==0 and (d*t**4+e*t**2+f+q)%p==0
  claims+= [f'({x[0]}:Int)%{p}≠{y[0]}', f'({a}*{t**4}+{b}*{t**2}+{c}+{l}:Int)%{p}=0',f'({d}*{t**4}+{e}*{t**2}+{f}+{q}:Int)%{p}=0']
  cert(f'pair{p}_{key}_{t}',claims)
  rows.append(r)
 co=[int(n) for n in W.inv_mod(p)*s.Matrix(rows[:3])%p]
 assert sum(t*16**i for i,t in enumerate(co))%p==rows[-1] and rows[0]
 cert(f'constant{p}_{key}',[f'({co[0]}+{t*t}*{co[1]}+{t**4}*{co[2]}:Int)%{p}={rows[t-1]}' for t in range(1,5)]+[f'({rows[0]}:Int)%{p}≠0'])
 print(p,key,'A in LAW-0159 sign, ascending',*[(-t)%p for t in co],'A(1)',(-rows[0])%p)
print('end Pole',file=lean)
