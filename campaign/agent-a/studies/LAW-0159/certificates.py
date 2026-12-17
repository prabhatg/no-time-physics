"""Emit determinant and resultant witnesses for kernel reduction."""
import csv, re
print('''import Std
namespace Data159
set_option maxHeartbeats 3000000
set_option maxRecDepth 4096
def discr (a b c : Int) := b*b - 4*a*c
def resultant (a b c d e f : Int) :=
  (a*f-c*d)*(a*f-c*d)-(a*e-b*d)*(b*f-c*e)''')
def thm(name,v):
 print(f'theorem {name} : {v} := by decide +kernel')
 print('#print axioms',name)
data=list(csv.DictReader(open('hidden.csv')))
for l,r in zip(open('tuning.log'),data,strict=True):
 # quadratic coefficients taken from the hidden contractions
 p,i,j,k,valid,x,y,L,Q=map(int,r.values())
 assert valid and not x and not y
 a,b,c,d,e,f=map(int,re.findall(r'\d+',l.split(' L ')[1].split(' gcd')[0].replace('x^2','x')))
 assert (a+b+c)%p==L and (d+e+f)%p==Q
 tag=f'p{p}_{i}{j}{k}'
 thm('force_'+tag,f'(({a}+{b}+{c}:Int)%{p} = {L}) ∧ ({L}:Int)%{p} ≠ 0')
 thm('second_'+tag,f'(({d}+{e}+{f}:Int)%{p} = {Q}) ∧ ({Q}:Int)%{p} ≠ 0')
 thm('roots_'+tag,f'({a}:Int)%{p} ≠ 0 ∧ ({c}:Int)%{p} ≠ 0 ∧ discr {a} {b} {c} % {p} ≠ 0')
 thm('coprime_'+tag,f'resultant {a} {b} {c} {d} {e} {f} % {p} ≠ 0')
rows={tuple(map(int,r[:3])):list(map(int,r[3:])) for r in csv.reader(open('mixedtraces.csv'))}
for p in (10009,10039):
 a,b=rows[p,1,0][0],rows[p,2,0][0]
 for j in range(1,90):
  c,d=rows[p,1,0][j],rows[p,2,0][j]
  if (a*d-b*c)%p:break
 print('-- columns 0 and',j)
 thm('independent'+str(p),f'({a}*{d}-{b}*{c}:Int)%{p} ≠ 0')
thm('simpleGraph','(1673360050630797022047113795451459284198895614798743643558617500:Int) % 7 = 4')
thm('mixedShear','(129167000:Int)%7 = 4 ∧ (-77060225:Int)%7 = 3 ∧ (192885495:Int)%7=5')
done=set()
for line in open('minkowski.log'):
 if line.startswith('irreducible'):break
 p,conj,tri,a,b,c,D,e=line.split()
 if tri in done or e=='1':continue
 done.add(tri)
 n=int(p)
 chunks=[f'discr {a} {b} {c} % {p} = {D}']
 t=int(D);r=1;k=(n-1)//2
 while k:
  if k%2:
   chunks.append(f'({r}*{t}:Int) % {p} = {r*t%n}')
   r=r*t%n
  k//=2
  if k:
   chunks.append(f'({t}*{t}:Int) % {p} = {t*t%n}')
   t=t*t%n
 assert r==n-1
 thm(f'euler_{tri}_{p}_{conj}', ' ∧ '.join(chunks))
assert len(done)==4
print('end Data159')
