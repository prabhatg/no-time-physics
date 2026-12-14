from geometry import w,v
from bench import shape,M,monad
from itertools import combinations_with_replacement as cw
from flint import nmod_mat,nmod_poly
import subprocess,csv
P=shape(w)
def search(p,writer):
 C=lambda r: list(cw(range(r,r+3),3))
 table=' '.join(str(P.get(a+b,0)%p) for a in C(0) for b in C(3))
 raw=subprocess.check_output(['./conic.tmp',str(p)],input=table,text=True).splitlines()
 print(p,'interpolants passing all rational points',len(raw),flush=True)
 def poly(a):return nmod_poly(a,p)
 def ev(F,q):
  z=poly([])
  for m,c in F.items():
   f=poly([int(c)%p])
   for i in m:f*=q[i]
   z+=f
  return z
 def vec(q,n):return [int(q[j]) for j in range(n)]
 def det(A):return int(nmod_mat(A,p).det())
 n=0;good=[]
 for l in raw:
  a,b,*R=map(int,l.split())
  x=[poly(R[i::3]) for i in range(3)]
  y=[poly([1]),poly([0,1]),poly([a,b])]
  q=x+y
  if ev(P,q):continue
  n+=1
  def diff(i):
   return sum((ev({m[:k]+m[k+1:]:c},q) for m,c in P.items() for k,j in enumerate(m) if i==j),poly([]))
  grad=[diff(i) for i in (0,1,2,5)]
  fixed=next(i for i in range(3) if R[i])
  J=[vec(grad[i].left_shift(j),10) for i in range(4) for j in range(3 if i<3 else 2) if (i,j)!=(fixed,0)]
  jac=det(J)
  def D(s,t):
   h=v[:]
   for i in (2,3,4):h[i]+=s
   h[3]+=t
   return det([vec(ev(F,q).left_shift(j),3)+vec(ev(G,q).left_shift(j),6) for i,(F,G) in enumerate(monad(h)) for j in range(2 if i<3 else 1)])
  # cofactor derivatives by replacing one column
  def cols(h):
   return [vec(ev(F,q).left_shift(j),3)+vec(ev(G,q).left_shift(j),6) for i,(F,G) in enumerate(monad(h)) for j in range(2 if i<3 else 1)]
  base=cols(v)
  def resp(I):
   new=cols([int(j in I) for j in range(14)])
   return sum(det(base[:i]+[r]+base[i+1:]) for i,r in enumerate(new))%p
  f=D(0,0);s=resp((2,3,4));t=resp((3,))
  assert f==det(base)
  writer.writerow([p,a,b,*R,jac,f,s,t])
  if jac*f*s*t:
   good.append([s,t])
   if nmod_mat(good,p).rank()==2:break
 rank=nmod_mat(good,p).rank() if good else 0
 print(p,'graphs tested',n,'pass',len(good),'gradient rank',rank,flush=True)
 return rank
with open('curves.csv','w',newline='') as fp:
 wr=csv.writer(fp,lineterminator='\n')
 wr.writerow('p a b x0 x1 x2 h0 h1 h2 z0 z1 z2 jac pf s t'.split())
 for p in (5,7,11,13):
  if search(p,wr)==2:break
