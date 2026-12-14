from verify import *
import random
mats1=[mats({i:1 for i in {r,dual(r)}}) for r in mons]
for seed in range(100):
 rnd=random.Random(seed)
 f=Matrix([rnd.randint(-3,3) for _ in range(12)])
 t=Matrix([1,rnd.randint(-3,3)])
 m=Matrix.hstack(*[M.T*f-A[0].T*t for M,A in mats1])
 ns=m.nullspace()
 v=sum([u*rnd.randint(1,5) for u in ns],Matrix.zeros(21,1))
 v=v.to_DM().clear_denoms(convert=True)[1].to_Matrix()
 p={i:int(w) for r,w in zip(mons,v) for i in {r,dual(r)}}
 if not all(p[q]%10007 for q in product((0,2),repeat=4)):continue
 print(seed,h((-2,-3,2,3),p),h((-2,-4,2,4),p))
 if h((-2,-3,2,3),p)[1]==0 and h((-2,-4,2,4),p)[1]==0:
  cohom(p);print(list(v));print(probe(p),list(f),list(t));check(p,10007)
  break
