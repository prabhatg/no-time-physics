from boxes import *
from itertools import permutations
rows=[(7,3,'7.0160034366','0.0000000045'),(9,4,'9.012183065','.000000082'),(27,13,'26.98153853','.00000011'),(48,22,'47.94794198','.00000038'),(195,78,'194.9647917','.0000010')]
def det(rows):
 if not rows:return Box(1)
 return sum((-1)**i*r*det([row[:i]+row[i+1:] for row in rows[1:]]) for i,r in enumerate(rows[0]))
def charges(data,full,unc=False):
 cols=[]
 for a,z,m,u in data:
  d=Q(u)*int(unc)
  f=a/Box(Q(m)-d,Q(m)+d) if full else Box(1)
  cols.append([Box(1)]+[f*i for i in atom(a,z)])
 return cols
def dot(w,c):
 return [sum(i*j for i,j in zip(w,line)) for line in zip(*c)]
for full in (False,True):
 data=rows if full else rows[1:]
 c=charges(data,full);n=len(c)
 # rows 1,Qh,Qdelta,(Ql),Qe
 assert n==4+full
 # common-factor determinants Qdelta and Ql almost collinear for physical masses
 def cof(c):
  p=[r[:n-1] for r in c]
  return [(-1)**i*det(p[:i]+p[i+1:]) for i in range(n)]
 d=cof(c)
 assert all(r.lo*r.hi>0 for r in d)
 w=[x/sum(r for r in d if r.lo>0) for x in d]
 if w[0].hi<0:w=[-a for a in w]
 q=dot(w,c)
 print('variable prefactor',full)
 for a,b in zip(data,w):print(a[0],b.show(15))
 print('affine contrast',*[i.show(18) for i in q])
 assert all(i.lo<=0<=i.hi and i.hi-i.lo<Q('1e-22') for i in q[:4])
 assert q[4].hi*q[4].lo>0
 k=q[4]
 print('mass drift', (k*Q(136,139)*Q('1e-18')).show(30))
 print('leading matched eta diff',(k*k*Q('1.6e-5')**2).show(30))
 print('signed ratio t/(Y/H)',(-k/Q('6.95')).show(16))
 rd=[round(x.lo,6) for x in w]
 for s in [-1,1]:
  group=[i for i,r in enumerate(rd) if s*r>0]
  rd[group[-1]]+=s-sum(rd[i] for i in group)
 assert sum(rd)==0
 print('rounded weights',*[str(x) for x in rd])
 print('rounded residuals',*[x.show(15) for x in dot(rd,c)])
 print('mass uncertainty stress',*[x.show(15) for x in dot(w,charges(data,True,True))])
 # nuisance cancellation and residual error in the printed recipes
 for lab,Z in [('round',dot(rd,c)),('mass-input',dot(w,charges(data,True,True)))]:
  if Z[1].hi*Z[1].lo>0: print('nulling relative h/e for',lab,(-Z[4]/Z[1]).show(4))
 # a 1% change of the surface term coefficient at fixed weights
 change=sum(wi*root(Q(1,ai),3)*Q('-.00036')*(Q(ai)/Q(mi) if full else 1) for wi,(ai,zi,mi,ui) in zip(w,data))
 print('surface 1 percent change in contrast',change.show(14),'nulling h/e',(-q[4]/change).show(4))
