"""Independent exact integer feasibility with every singlet type constrained in turn."""
from screen import *
import z3 as z
def main():
 calls=set();allops=set();counts=Counter()
 for i,c,_,Q,L,T,F,H,S,O in read():
  if not T:continue
  for A in powerset(O):
   G=tuple(sorted(S+list(A)))
   calls.update([(G,net(t+r,h)) for t,r,h in product(T,T,H)]+[(G,net(t+f+h)) for t,f,h in product(T,F,H)]+[(G,net(f,h)) for f,h in product(F,H)])
   allops.update([(G,net(t+f+g)) for t,f,g in product(T,F,F)]+[(G,net(t+r+p+f)) for t,r,p,f in product(T,T,T,F)])
 last=None
 for S,q in sorted(calls|allops):
  if last!=S:
   solver=z.Solver()
   X={a:z.Int('m'+a) for a in S}
   Q=z.IntVector('q',5)
   solver.add(*(v>=0 for v in X.values()))
   for i,b in zip(I,Q):solver.add(b+sum(((i==j)-(i==k))*v for (j,k),v in X.items())==0)
   last=S
  solver.push()
  solver.add(*(v==n for v,n in zip(Q,q)))
  ok,E=supports(S,q)
  def verify(cond,goal):
   solver.push();solver.add(cond);r=solver.check();solver.pop()
   assert r==(z.sat if goal else z.unsat)
   counts[str(r)]+=1
  verify(True,ok)
  if ok and (S,q) in calls:
   for e,v in X.items():verify(v>0,e in E)
  solver.pop()
 print('distinct charges plus support',len(calls|allops),'dressing or mixing',len(calls))
 print('direct integer checks',sorted(counts.items()))
if __name__=='__main__':main()
