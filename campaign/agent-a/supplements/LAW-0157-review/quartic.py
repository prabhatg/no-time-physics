"""Independent double-primitive attack on QQQL and uude."""
from bench import *
from geometry import v,w
f=monad(v)
p=shape(w)
q=10009
def shift(j):return (-j)%3
def weight(j):return (-1 if j<3 else 1)*shift(j)
def coin(j,i,m):
 return j//3,i,rot(m,-shift(j))
def add1(row,key,a):
 n=(row.get(key,0)+a)%q
 if n:row[key]=n
 elif key in row:del row[key]
def target():
 for j in (0,3):
  for i in range(4):
   for m in M(3+i+(j<3),3+i+(j>=3)):
    if deg(m)[1]==0:yield coin(j,i,m)
def syz(shape=True):
 for j,k in [(0,1),(0,3),(0,4),(0,5),(3,4)]:
  for i in range(3):
   a=(j<3)+(k<3)
   for m in M(2+i+a,4+i-a):
    if (deg(m)[1]+weight(j)+weight(k))%3:continue
    row={}
    for b,c,sgn in [(j,k,1),(k,j,-1)]:
     for h,d in enumerate(f[b]):
      for n,t in d.items():add1(row,coin(c,i+h,mul(m,n)),sgn*t)
    yield row
 if shape:
  for j in (0,3):
   for i in range(4):
    for m in M(i+(j<3),i+(j>=3)):
     if deg(m)[1]==0:
      yield {coin(j,i,mul(m,n)):t for n,t in p.items()}
def h4():
 def h(i):return sum(1 for m in M(i,i) if not deg(m)[1] and orbit(m)[0]==m)
 return sum(h(i)-h(i-3) for i in range(4,9))
def labels():
 for j in range(6):
  for i in range(2):
   for m in M(1+i+(j<3),1+i+(j>=3)):
    yield j,i,m
 for i in [1,2]:
  for m in M(i-1,i-1):
   yield -1,i,m
def liftframe():
 R={}
 for r,l in zip(relations(2,v,p),labels(),strict=True):
  a=reduce({**{(i,0,m):t%q for (i,m),t in r.items() if t%q},(-1,l[0],(l[1],)+l[2]):1},R,q)
  i=max(a)
  if i[0]<0:continue
  c=pow(a[i],-1,q)
  R[i]={k:t*c%q for k,t in a.items()}
 assert len(R)==359
 return R
def prim(A,B,R):
 y=eff(A,B,{},q)
 a=reduce({(i,0,m):t for (i,m),t in y.items()},R,q)
 assert all(i<0 for i,j,m in a)
 z=y.copy()
 for (_,j,im),t in a.items():
  i,m=im[0],im[1:]
  for h,r in enumerate(f[j] if j>=0 else [p]):
   for n,b in r.items():add1(z,(i+h,mul(m,n)),b*t)
 assert not z
 return {(j,im[0],im[1:]):-t%q for (_,j,im),t in a.items() if j>=0}
def channel(a,b,c,d,R):
 u=prim(a,b,R)
 v=eff(c,d,{},q)
 z={}
 for (j,i,m),t in u.items():
  for (h,n),s in v.items():
   assert (weight(j)+deg(m)[1]+deg(n)[1])%3==0
   add1(z,coin(j,i+h,mul(m,n)),s*t)
 return z
def direct():
 z=list(target())
 m=list(syz())
 print('dimensions',len(m),len(z),h4(),flush=True)
 sz=set(z)
 assert all(set(r)<=sz for r in m)
 H=frame(m,q)
 print('rank syz',len(H),'excess',len(z)-h4()-len(H),flush=True)
 assert len(z)-h4()-len(H)==1
 A,B=sectors(1,v,None,q)
 Q,u,d,L,e,N=map(lambda a:B[(-a[0]%3,-a[1]%3)],[(2,1),(2,2),(0,2),(0,0),(2,0),(1,0)])
 R=liftframe()
 out=[]
 for a,b,c,g in [(Q[0],Q[0],Q[1],L[0]),(u[0],d[0],u[1],e[0])]:
  y=channel(a,b,c,g,R)
  n=channel(c,g,a,b,R)
  add(n,y,-1,q);assert not reduce(n,H,q)
  add(y,channel(a,g,c,b,R),-1,q)
  t=reduce(y,H,q)
  out.append(t)
 assert out[0] and out[1]
 return out
if __name__=='__main__':direct()
