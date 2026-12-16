import band as tr
from flint import arb_mat as mat,arb
from itertools import combinations
from z3 import unsat
cases=list(tr.results())
print('unit seagull and required odd, absolute error <1 tick of 1e-10')
for i,p,s in cases:
 full,born,sta,dyn,base,S,T,SS,TT,ST,k=s
 assert k<0
 assert abs(dyn)>abs(born)/100
 assert abs(sta)>abs(born)/100
 print(i,p,tr.tick(-sta/k),tr.tick(-dyn/k),tr.tick(abs(dyn/born)))
print('dual witness, omitted row and minimum maximum error/Born, absolute error <1 tick of 1e-10')
for selection in combinations(range(8),7):
 m=mat([cases[i][2][4:] for i in selection])
 y=m.transpose().solve(mat([[1]]+[[0]]*6))
 b=sum(abs(y[j,0]*cases[i][2][1]) for j,i in enumerate(selection))
 print(next(iter(set(range(8))-set(selection))),tr.tick(1/b))
 assert 1/b>arb('.09')
 if 5 not in selection:
  assert 1/b>arb('.284')
  print('dual y, absolute error <1 tick of 1e-10',*map(tr.tick,y.entries()))
from z3 import SolverFor, Reals
for start in [0,4]:
 ref=cases[start][2]
 print('resolution',cases[start][0])
 rows=[]
 for i in [1,2,3]:
  test=cases[start+i][2]
  ratio=test[-1]/ref[-1]
  assert ratio>0
  row=[x-ratio*y for x,y in zip(test[4:-1],ref[4:-1])]
  denominator=abs(test[1])+ratio*abs(ref[1])
  rows.append((row,denominator))
  print('P',i+1,'normalized coefficients (1e-10)',*map(tr.tick,[x/denominator for x in row]))
  if i==3:
   assert all(v<0 for v in row)
   assert -row[0]/denominator>arb('1.38')
 for ps,pt in [(1,1),(-1,1),(1,-1),(-1,-1)]:
  solver=SolverFor('QF_NRA')
  solver.set(timeout=12000)
  x,y=Reals('x y')
  solver.add(x>=0,y>=0)
  terms=[1,x,y,x*x,y*y,x*y]
  signs=[1,ps,pt,1,1,ps*pt]
  scale=10**22
  for row,den in rows:
   ticks=[int((v*sig*scale/den).floor().unique_fmpz()) for v,sig in zip(row,signs)]
   lo=sum(w*z for w,z in zip(ticks,terms))
   hi=lo+sum(terms)
   solver.add(lo<=scale//100,hi>=-scale//100)
  result=solver.check()
  print(ps,pt,result)
  assert result==unsat
