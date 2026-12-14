"""First the shared-field veto. Only then run the independent four-gate screen."""
from itertools import product,combinations
from collections import Counter
import z3 as z
import csv,sys
E='21 23 41 43 25'.split()
T=['2','2','4'];F=['25','45','45']
def excess(a,b=''):
 n,r=divmod(len(a)-len(b),5);assert r==0
 return tuple(a.count(i)-b.count(i)-n for i in '12345')
def check(q,S,label,f):
 m={e:z.Int('x'+e) for e in S}
 solver=z.Solver()
 solver.add(*(v>=0 for v in m.values()))
 for i,u in zip('12345',q):
  solver.add(sum(((a==i)-(b==i))*v for (a,b),v in m.items())==-u)
 def sat(cond):
  solver.push();solver.add(cond);r=solver.check();solver.pop()
  assert r!=z.unknown
  counts[str(r)]+=1
  return r==z.sat
 ok=sat(True)
 uses={e for e in m if sat(m[e]>0)}
 f.writerow([' '.join(S),label,' '.join(map(str,q)),int(ok),' '.join(sorted(uses))])
 return ok,uses
counts=Counter()
def gate():
 f=csv.writer(open('veto.csv','w'),lineterminator='\n')
 f.writerow('graph operator excess permitted possibleTypes'.split())
 for S in (E,E[:-1]):
  needed=set();mass=set();up=[];down=[]
  for i,j in product(range(3),repeat=2):
   for x,q,target in [('up',excess(T[i]+T[j],'24'),up),('down/lepton',excess(T[i]+F[j]+'24'),down)]:
    ok,u=check(q,S,x+str(i+1)+str(j+1),f)
    target.append(int(ok));needed|=u
  for i,a in enumerate(F):
   ok,u=check(excess(a,'24'),S,'L'+str(i+1)+'Hu',f)
   mass|=u
  # L Hd has hypercharge -1. All singlets have hypercharge zero.
  assert -1-1!=0
  print('active types',S,'Yukawa insertions',sorted(needed),'mixing insertions',sorted(mass))
  if mass&needed:raise SystemExit('STOP '+min(mass&needed))
  print('PASS no shared type. up',up,'down/lepton',down)
 print('veto solver',sorted(counts.items()))
def proton():
 counts.clear()
 f=csv.writer(open('proton.csv','w'),lineterminator='\n')
 f.writerow('graph operator excess permitted possibleTypes'.split())
 for S in (E,E[:-1]):
  for i,j,k in product(range(3),repeat=3):
   assert not check(excess(T[i]+F[j]+F[k]),S,'TFF%d%d%d'%(i,j,k),f)[0]
   for l in range(3):
    assert not check(excess(T[i]+T[j]+T[k]+F[l]),S,'TTTF%d%d%d%d'%(i,j,k,l),f)[0]
 print('all indices, both graphs, proton solver',sorted(counts.items()))
 # Deliberately add unavailable arrows to show the solver can turn on the operators.
 assert check(excess('2'+'45'+'25'),E+['12','35'],'controlTFF',f)[0]
 assert check(excess('224'+'45'),E+['12','34'],'controlTTTF',f)[0]
 print('added arrows permit both control operators',sorted(counts.items()))
if __name__=='__main__':
 gate()
 if 'filter' in sys.argv:proton()
