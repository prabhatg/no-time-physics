"""Kernel-reduce independent minor witnesses from the saved direct reductions."""
import csv,itertools
from collections import defaultdict
from residue import compute
rows=defaultdict(list)
with open('choices.csv') as f:
 next(f)
 for r in csv.reader(f):
  rows[tuple(r[:6])].append(list(map(int,r[8:])))
assert len(rows)==72
M,N=compute()
for H in [M,N]:
 print('-- exact minor input',[[tuple(str(466581*x) for x in e) for e in r[:2]] for r in H])
print('''import Std
namespace Tests
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
def det (a b c d e f g h i : Int) := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
''')
for key,X in rows.items():
 q=int(key[0]);name='case'+'_'.join(key)
 def test(cols):
  a,b,c,d,e,f,g,h,i=[r[j] for r in X for j in cols]
  return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%q
 assert len(X)==3
 if key[4]!='0':
  c=next(c for c in itertools.combinations(range(9),3) if test(c))
  expr='det '+' '.join(str(r[j]) for r in X for j in c)
  print('-- columns',c)
  goal=f'({expr}) % {q} ≠ 0'
 elif key[-1]=='QQQL':
  assert not any(test(c) for c in itertools.combinations(range(9),3))
  a,b,c,d=next((x[j],x[k],y[j],y[k]) for x,y in itertools.combinations(X,2)
   for j,k in itertools.combinations(range(9),2) if (x[j]*y[k]-x[k]*y[j])%q)
  goal=f'(({a}:Int)*{d}-{b}*{c}) % {q} ≠ 0'
 else:
  assert not any(map(any,X))
  continue
 print('theorem '+name+' : '+goal+' := by decide +kernel')
 print('#print axioms '+name)
print('end Tests')
