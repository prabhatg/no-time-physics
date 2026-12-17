"""Turn retained residues into checkable determinant and null facts."""
import ast,csv,itertools
from fractions import Fraction
from pathlib import Path
print('''import Std
namespace Certificates
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
def det (a b c d e f g h i : Int) := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)''')
def thm(name,expr):
 print(f'theorem {name} : {expr} := by decide +kernel')
 print('#print axioms',name)
def minor(p,name,A):
 assert len(A)==3
 for perm in itertools.combinations(range(len(A[0])),3):
  a,b,c,d,e,f,g,h,i=[r[j] for r in A for j in perm]
  v=(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%p
  if v:break
 assert v
 print('-- columns',perm)
 expr='det '+' '.join(str(x) for x in [a,b,c,d,e,f,g,h,i])
 thm(name+str(p),f'({expr}) % {p} = {v} ∧ ({expr}) % {p} ≠ 0')
rows=list(csv.reader(open('jet.csv')))[1:]
assert len(rows)==24
for p in [10009,10039]:
 for c in ['uude','uddN']:
  for mode in ['normal','scale']:
   A=[list(map(int,r[5:])) for r in rows if r[:3]==[mode,str(p),c]]
   assert len(A)==3 and all(len(x)==9 for x in A)
   if mode=='normal':minor(p,c,A)
   else:thm('null'+c+str(p),' + '.join(str(t) for r in A for t in r)+' = 0')
 z=next(i for i in range(2,p) if pow(i,3,p)==1)
 thm('root'+str(p),f'({z}^2+{z}+1)%{p}=0')
 def red(t):
  a=Fraction(t)
  return a.numerator*pow(a.denominator,-1,p)%p
 data=list(csv.reader(open('dirac.csv')))[1:]
 for c in ['Qu','Qd','Le','LN']:
  A=[[None]*3 for j in range(3)]
  for name,i,j,a,b in data:
   if name==c:A[int(i)][int(j)]=(red(a)+z*red(b))%p
  minor(p,c,A)
for l in Path('jetreview.log').read_text().splitlines()[1:]:
 minor(100003,l.split()[0],ast.literal_eval(l.split(' rows ')[1].split(' minor ')[0]))
print('end Certificates')
