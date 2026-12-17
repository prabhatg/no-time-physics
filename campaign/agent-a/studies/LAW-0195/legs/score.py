"""Integer bounds at common scale S. All energies and scores positive.
Separated global cutoff minimum uses restriction interlacing away from k."""
from grid import grid,cases
import itertools,csv,sys
from math import isqrt
S=10**10
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def ratio(a,b):
 assert min(a+b)>0
 return S*a[0]//b[1],-(-S*a[1]//b[0])
def root(u):return isqrt(u),isqrt(u)+1
def speed(a,b):
 return isqrt(a[0]**2-b[1]**2)//2,isqrt(a[1]**2-b[0]**2)//2+1
def residual(a,b):
 return (a[0]**2-b[1]**2-4*S*S)//(2*S),-(-(a[1]**2-b[0]**2-4*S*S)//(2*S))
def gate(a):
 if a[0]>=99*S//100 and a[1]<=101*S//100:return 1
 assert a[0]>101*S//100 or a[1]<99*S//100,a
 return 0
target=root(8*S*S)
out=csv.writer(sys.stdout,lineterminator='\n')
labels='E0 E2 T0 T2 score cutT0 cutT2 cutScore spread kinetic even odd separated binding coupled'.split()
out.writerow('W L invH X weight cap speedPass gapPass cutPass'.split()+[x+y for x in labels for y in ('Lo','Hi')])
for line,case in zip(open('levels.txt'),cases(),strict=True):
 W,L,j,f,m,dg,de,e,*vals=map(int," ".join(line.split("|")[::2]).split())
 assert case==(W,L,j,f,m) and e==100
 w=list(map(int,grid(*case).split()[5:5+L]))
 def interval(x,n=1):return x-e*n,x+e*n
 lines=[]
 for a in (0,1):
  z=vals[:1+L//2];del vals[:len(z)]
  assert abs(z[0]-S)<=1 and min(z)==z[0]
  lines.append(z+z[-2:0:-1])
 K=2*L//W
 T=[];C=[]
 for k in (0,K):
  v=[lines[1][i]+lines[0][(k-i)%L] for i in range(L)]
  T.append(interval(min(v),2))
  if f:
   i,y=vals[:2];del vals[:2]
   assert v[i]==min(v)
   C.append((max(min(y-e,min(v[:i]+v[i+1:])-2*e),T[-1][0]),y+e))
  else:C.append(T[-1])
  assert C[-1][1]<3*S-4*e
 free=(w[K],)*2
 speeds=[speed(free,(S,S))]+[speed(interval(z[K]),interval(z[0])) for z in lines]
 res=[residual(free,(S,S))]+[residual(interval(z[K]),interval(z[0])) for z in lines]
 for cap in range(1+(not m and j!=16)):
  x,y=map(interval,vals[:2]);del vals[:2]
  def score(U):
   den=sub((isqrt(U[0][0]**2+4*S*S),isqrt(U[0][1]**2+4*S*S)+1),
           (isqrt(x[0]**2+4*S*S),isqrt(x[1]**2+4*S*S)+1))
   return ratio(sub(U[1],y),den)
  r=ratio(sub(T[1],y),sub(target,(isqrt(x[0]**2+4*S*S),isqrt(x[1]**2+4*S*S)+1)))
  c=score(C)
  assert gate(r)==gate(score(T))
  speeds4=speeds+[speed(y,x)]
  spread=ratio(tuple(map(max,zip(*speeds4))),tuple(map(min,zip(*speeds4))))
  u=residual(T[1],T[0]);v=residual(y,x)
  rows=[x,y,*T,r,*C,c,sub(spread,(S,S)),*res,u,sub(v,u),v]
  assert all(lo<=hi for lo,hi in rows)
  out.writerow([W,L,j,1+2*f,m,cap,gate(spread),gate(r),gate(c)]+[t for row in rows for t in row])
 assert not vals
