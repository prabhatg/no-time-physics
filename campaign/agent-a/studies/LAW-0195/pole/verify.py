"""Independent Arb verifier. Every rotation is checked by congruence."""
import json,sys,math
from flint import arb as A,arb_mat as Mat,ctx
import numpy as np
ctx.prec=110
assert __debug__
def diag(x):
 m=Mat(len(x),len(x))
 for i,v in enumerate(x):m[i,i]=v
 return m
def mid(x):return np.array(x.tolist(),dtype=float)
def basis(x):
 w,q=np.linalg.eigh(mid(x))
 n=len(w)
 Q=Mat(q.tolist())
 I=diag([1]*n)
 D=list(map(A,w.tolist()))
 T=Q.transpose()
 def check(m):assert sum(u*u for u in m.entries())<A('1e-22')
 check(T*Q-I)
 check(T*x*Q-diag(D))
 return D,Q
def positive(m):
 D,Q=basis(m)
 assert all(d>A('1e-11') for d in D)
def neg(m):
 r=Mat([np.linalg.eigh(mid(m))[1][:,0].tolist()])
 assert (r*m*r.transpose())[0,0]<0
def row(W,L,P,lower,upper,lo,hi,raised,e=A(1)/8):
 half=L//2
 idx=range(L); t=[2*A.pi()*j/L for j in idx]
 pitch=2*A.pi()/W; V=(L*pitch)**3
 h=A(W)/L
 k=[2*(x/2).sin()/pitch for x in t]
 w=[(3*(pitch.cosh()+2)/(2+x.cos())-2).acosh()/pitch for x in t]
 om=[(9/(2+x.cos())-2).acosh()/pitch if j else A(0) for j,x in enumerate(t)]
 for a in range(1,L):
  for j in range(1,L):assert om[a]+om[j]>om[(a+j)%L]
 pairs={}
 for y in idx:
  for z in idx:
   key=tuple(sorted([min(y,L-y),min(z,L-z)]))
   pairs[key]=pairs.get(key,0)+1
 cost=[706*min(min(j,L-j)*W,P*W) for j in idx]
 assert all(cost[j]+cost[l]>=cost[(j+l)%L] for j in idx for l in idx)
 c=[A(x)/(1000*L) for x in cost]
 b=h*(A(1)/4 if P else A(3)/5)
 U=[];O=[];G=[];M=[A(0)]*L;J=[];div=[]
 for j in idx:
  potential=A(0);os=[];gs=[]
  for (u,v),n in pairs.items():
   if j==u==v==0:continue
   trans=k[u]**2+k[v]**2
   d=k[j]**2+trans
   ell=(om[j]**2+om[u]**2+om[v]**2).sqrt()
   assert ell>c[j]+b
   potential+=e*n/(V*d)
   os.append(ell);gs.append(e*n*trans/(2*V*ell*d))
  U.append(potential)
  O.append(os);G.append(gs)
  div.append(sum(g/(o-c[j]-b) for g,o in zip(gs,os)))
  J.append([])
  for i in idx:
   cur=((w[i]-w[i-j])/k[j] if j else
        (2+(pitch*w[i]).cosh())*t[i].sin()/((2+t[i].cos())*(pitch*w[i]).sinh()))
   J[-1].append(cur)
   M[i]+=div[-1]*(cur*cur)
 tick=lambda z:A(z)/10**8
 low=list(map(tick,lower+lower[-2:0:-1]))
 up,tlo,thi,rise=map(tick,[upper,lo,hi,raised])
 assert tlo<thi<rise
 def line(p,x,below):
  f=w[p]-x
  for j in idx:
   i=p-j
   a=w[i]-x
   if below:
    a-=M[i]
    assert a+c[j]+2*b>0,(p,j,x,w[i],M[i],c[j],b)
   assert all(a+o>0 for o in O[j])
   f-=(J[j][p]*J[j][p]) * sum(g/(a+o) for g,o in zip(G[j],O[j]))
  assert (f>0 if below else f<0)
 for p in idx:line(p,low[p],True)
 line(P//2,up,False)
 edge=2*low[P//2]
 assert up>low[P//2] and edge>thi
 for p in idx:
  for q in idx:
   if p!=P//2 or q!=P//2:assert low[p]+low[q]+om[(P-p-q)%L]>2*up
 def emission(j,R):
  B=Mat(L,L)
  for p in idx:
   B[(p-j)%L,p]=J[j][p]
   B[p,p]-=J[j][R-p]
  return B
 C=Mat([[-U[i-l] for l in idx] for i in idx])
 def matter(R):return C+diag([w[p]+w[R-p] for p in idx])
 # Reconstruct current norm sums by outer products at each output row.
 def correction(R):
  m=Mat(L,L)
  for j in idx:
   for p in idx:
    row=((p,-J[j][R-p]),((p+j)%L,J[j][(p+j)%L]))
    for a,f in row:
     for d,g in row:m[a,d]+=div[j]*f*g
  return m
 H=matter(P)
 target=[tlo,rise,thi]
 forms=[H,H+Mat([[A(1)/(10*L)]*L for _ in idx]),H]
 epsilon=A('2e-10')
 for j in idx:
  R=(P-j)%L
  plain=matter(R)
  X=emission(j,P)
  for below in (True,False):
   D,Q=basis(plain-correction(R) if below else plain)
   if below:assert all(l+c[j]+2*b>rise+epsilon for l in D)
   B=Q.transpose()*X
   for s in ((0,1) if below else (2,)):
    x=target[s]
    assert all(abs(o-x)<12 for o in O[j])
    omega=min(O[j],key=float)-A('1e-15')
    assert all(o>omega for o in O[j]) and all(l+omega>x+epsilon for l in D)
    terms=[]
    for l in D:
     y=l-x+(-epsilon if below else epsilon)
     terms.append(sum(g/(y+o) for g,o in zip(G[j],O[j])))
    forms[s]=forms[s]-B.transpose()*diag(terms)*B
 for m,x,check in zip(forms,target,(positive,positive,neg)):
  check(m-diag([x]*L))
 r=1+math.isqrt(half)
 def work(d):return sum(U[j]*(1-(t[j]*d).cos()) for j in idx)
 force=(work(r+1)-work(r))/pitch
 ratio=r*(r+1)*pitch**2*force*4*A.pi()/e
 assert work(1)>0 and abs(ratio-1)<A('.1')
 weak=U[0]-2*(J[0][P//2]*J[0][P//2])*sum(g/o for g,o in zip(G[0],O[0]))
 assert weak>0
 def report(z):
  m=round(float(z)*10**9)
  assert abs(z*10**9-m)<1
  return m
 return (W,L,P,2*lower[P//2],2*upper,lo,hi,raised,*map(report,[work(1),force,ratio,om[2*L//W],weak,U[0]]))
if __name__=='__main__':
 data=[json.loads(x) for x in open('roots.jsonl')]
 assert [v[:3] for v in data]==[[W,L,P] for W in (8,16) for L in (16,32,48,64) for P in (0,2*L//W)]
 for x in data:
  if len(sys.argv)==1 or x[1]==int(sys.argv[1]):
   print(*row(*x),flush=True)
