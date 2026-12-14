"""Index, Chern classes, slopes and projected cohomology before flavor tests."""
from model import *
from math import prod
B=[L[0],(-1,-1,2,2),(-1,-1,2,2),L[2],(1,1,0,0),(1,1,0,0)]
C=[(-1,1,2,2),(1,1,0,2)]
J=list(range(4))
def ch(v):
 c=[2*sum(v[j]*v[k] for j,k in combinations(J,2) if i not in (j,k)) for i in J]
 return (*v,*c,2*sum(prod(v[j] for j in u) for u in combinations(J,3)))
def total(V):return tuple(map(sum,zip(*map(ch,V))))
def index(v):return ch(v)[-1]+2*sum(v)
def slopes(t):
 k=[4*sum(t[j]*t[l] for j,l in combinations(J,2) if i not in (j,l)) for i in J]
 return k,[s.factor(sum(a*b for a,b in zip(k,v))) for v in L]
if __name__=='__main__':
 a=total(L); assert a==add(total(B+[L[4]]),neg(total(C)))
 assert a[:4]==(0,)*4 and a[-1]==-12
 gap=[24+x for x in a[4:8]]
 assert min(gap)>=0
 print('ch1, ch2, integral ch3',a,'c3',2*a[-1],'gap',gap)
 print('line indices',list(map(index,L)))
 assert sum(map(index,L))==sum(index(add(v,w)) for v,w in combinations(L,2))==-12
 print('index V = index wedge2 V = -12 above, -3 below')
 r=s.Symbol('r',positive=True)
 for m in [1,2]:
  k,mu=slopes((1+r,1,1+m*r,1));x,y,z,w,h=mu
  assert x.is_positive and z.is_positive and w.is_negative and s.factor(y+h).is_negative
  assert (h==0 if m==1 else h.is_positive) and s.simplify(sum(mu))==0
  if m==1:
   assert all(s.factor(p).is_positive for p in [k[1]-k[0],k[0]+k[1]-2*k[2]])
  print('t=(1+r,1,1+%dr,1)'%m,'line slopes',mu,'V zero, U',-h/4)
 # The possible connecting map for the full extension is tested AFTER the gate.
 matter={'T2':2,'T4':1,'F25':1,'F45':2}
 for seed in seeds:
  for ab in product(range(2),repeat=2):
   for name in fields:
    H=cohom(fields[name],*ab,seed)[0]
    if name.startswith('S'):continue
    doublet=int(name in ('F24','Hu') and ab!=(0,0))
    assert H==(0,matter.get(name,0)+doublet,doublet,0)
   for e in ['21','23','41','43','25']:
    assert len(reps('S'+e,ab,seed))==dict(zip(['21','23','41','43','25'],[3,5,3,1,3]))[e]
  assert {k[1:] for k in fields if k.startswith('S') and reps(k,(0,0),seed)}=={'21','23','41','43','25'}
 print('protected monad: 3 tens, 3 matter five-bars, 3 N, one Higgs pair, no color partners')
 print('full extension: U-Higgs survives iff projected connecting map is zero')
