"""Explicit full cochain lifts, primitives, Massey classes and three bundle gradients."""
from cech import *
import sympy as sp
from collections import Counter
from csv import writer
rawchars={'U':0,'S54':1,'F24':1,'T3':0,'S13':0,'F35':0,'S25':1,'S42':0,'S41':0,'S15':1,'S34':0}
def run(seed,rev):
 setseed(seed)
 @cache
 def reps(name,char):
  out=[]
  for k,e,t,c in basis(degree(name)):
   if c==char and t==1:
    v=lift(k,e,rev)
    assert all(not j&~k and character(j,m)==char and q(n)-pc(j)==1 for j,m,n in v)
    out.append(v)
  return out
 def B(key):return reps(key,rawchars[key])
 def C(a,b,c):return trace(cup(cup(a,b),c))
 print('seed',seed,'last pivot' if rev else 'first pivot')
 s,=B('S54');f,=B('F24');u,=B('U')
 o,=reps('F24',0)
 R=C(s,f,u)
 assert abs(R)==1 and C(f,s,u)==-R and C(s,o,u)==0
 print('R',R,'swapped',C(f,s,u),'wrong parity',C(s,o,u),'lift sizes',len(s),len(f),len(u))
 assert not basis(degree('T1')) and not basis(degree('F15'))
 # S13 action on T3 and F35 with spectator F24.
 for name,ct,cg,cf in [('QdL',0,0,0),('QLd',0,1,1),('udd',1,1,0),('eLL',1,0,1)]:
  out=[];sizes=Counter()
  h,=reps('F24',cf);g,=reps('F35',cg)
  for t,z in product(reps('T3',ct),B('S13')):
   a=cup(t,z);b=cup(z,g)
   p=primitive(a,rev);r=primitive(b,rev)
   assert all(k&1==0 for V in (t,z,g,h,p,r) for k,e,m in V)
   left=cup(p,g);right=cup(t,r)
   assert cup(a,g)==cup(t,b)
   cls=accum(left.copy(),right)
   assert not D(cls)
   pair=cup(cls,h)
   assert not D(pair)
   # Stronger exactness: H^2(-24) only at mask 15, absent here.
   w=primitive(cls,rev)
   assert D(cup(w,h))==pair
   out.append(trace(pair))
   sizes.update(dict(ts=len(a),sg=len(b),p=len(p),r=len(r),cls=len(cls),pair=len(pair)))
  print(name,out,'total cochain sizes',*sizes.values())
  assert out==[0]*4
 # Exploratory: only other one-insertion TFF on this row.
 assert not basis(degree('F13')) and not basis(degree('F14'))
 count=0
 for x,y in product(range(2),repeat=2):
  for g,z,h,t in product(reps('F35',x),B('S15'),reps('F45',y),reps('T2',1^x^y)):
   p=primitive(cup(g,z),rev);r=primitive(cup(z,h),rev)
   assert all(not k&5 for V in (g,z,h,t,p,r) for k,e,m in V)
   a=accum(cup(p,h),cup(g,r))
   assert not D(a) and not trace(cup(a,t))
   assert D(primitive(a,rev))==a
   count+=1
 assert count==16
 print('S15 F35 F45 T2',count,'zero components')
 # Independent extension obstructions from monomial residue on actual cochains.
 mats=[]
 for left,right,dual,rank in [('S25','S54','S42',1),('S54','S41','S15',2),('S41','S13','S34',4)]:
  M=sp.Matrix([[C(x,y,w) for x,y in product(B(left),B(right))] for w in B(dual)])
  assert M.rank()==rank
  print(left,right,'versus',dual,'rank',rank,M.tolist())
  mats.append(M)
 return R,mats
def main():
 w=writer(open('bases.csv','w'),lineterminator='\n')
 w.writerow('bundle mask degree parity exponents'.split())
 for name in [*rawchars,'T1','F15','F25','O','T2','F45']:
  entries=basis(degree(name))
  for k,e,t,c in entries:
   assert not any(l&k==l and l!=k and t2==t+1 for l,_,t2,_ in entries)
   w.writerow([name,desc(k),t,c,' '.join(map(str,e))])
  if not entries:w.writerow([name,'empty','','',''])
 a=[run(seed,rev) for seed in seeds for rev in (False,True)]
 assert all(x==a[0] for x in a)
 print('VERIFIED two equation sets x two homotopies, every primitive checked by D')
if __name__=='__main__':main()
