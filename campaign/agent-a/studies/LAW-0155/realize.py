"""Reconstruct the actual joined extension and chase the exact pair and color channels."""
from cups import *
from mix155 import mix
def laurent(r):
 a,b,k,l=r
 return a-3,-1-a,b-5,-1-b,1-k,k,1-l,l
def bridge():
 # Compare the reduced formula to the full residue on all ambient inputs.
 # No kernel condition on the S column needed in this order:
 # F and Hu already share a top overlap so the S correction contributes zero.
 u=lift(*reps("Hu",weak,155)[0],False)
 for j,r in enumerate(mix.mons):
  P={t:1 for t in (r,mix.dual(r))}
  polys[-1]={tuple(v for x in t for v in (2-x,x)):1 for t in P}
  setseed(-1)
  columns=[]
  for a in mix.S:
   w={}
   for t,c in a.items():accum(w,inc(1,laurent(t)),c)
   columns.append(w)
  a=s.Matrix([[residue(w,cup(lift(*f,False),u)) for w in columns] for f in reps('F45',weak,155)])
  assert a==mix.mats(P)[1][0],(j,a)
 print('reduced mixing equals full AW residue on 21 x 2 x 15 inputs')
def build(seed):
 setseed(seed)
 P={e[1::2]:v for e,v in polys[seed].items()}
 A,B=mix.mats(P)
 basis=reps('S25',zero,seed)
 R=s.Matrix([[w.get(laurent(min(r)),0) for r in mix.S] for _,w in basis]).T
 assert R.rank()==3 and (A*R).is_zero_matrix
 M=B[0]*R
 data=[int(row['residue']) for row in csv.DictReader(open('tensors.csv')) if row['seed']==str(seed) and row['tensor']=='mix' and row['H']=='01']
 assert M==s.Matrix(2,3,data) and M.rank()==2
 v=vec(M)
 assert any(v) and not any(M*s.Matrix(v))
 coord=list(map(int,R*s.Matrix(v)))
 print(seed,'M on kernel agrees, individual extension basis vectors mix', [int(any(col)) for col in (M[:,j] for j in range(3))])
 for reverse in (False,True):
  @cache
  def H1(name,h):return [lift(*f,reverse) for f in reps(name,h,seed)]
  ext={}
  for a,c in zip(H1('S25',zero),v):accum(ext,a,c)
  assert ext and not D(ext)
  count=Counter()
  def solve(label,a,b):
   z=cup(a,b)
   assert not D(z)
   p=primitive(z,reverse)
   assert D(p)==z
   count[label]+=1
  for h in (zero,weak):
   for b in H1('F45',h):solve('S25-F45',ext,b)
   for left,right in [('T2','T4'),('T4','T2'),('T2','F45'),('T4','F25')]:
    for a,b in product(H1(left,h),H1(right,h)):solve(left+'-'+right,a,b)
  print('pivot',int(reverse),'primitive equations',sorted(count.items()))
 return {'S25_in_kernel_basis':v,'orbit_indices':[min(r) for r in mix.S],'S25_in_orbits':coord,'polynomial_indices':mix.mons,'coefficients':[P[i] for i in mix.mons]}
if __name__=='__main__':
 bridge()
 with open('extension.json','w') as f:print(json.dumps({s:build(s) for s in seeds},indent=1),file=f)
