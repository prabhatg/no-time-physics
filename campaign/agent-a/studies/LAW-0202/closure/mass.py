import sys
sys.path.insert(0,'../fermion')
from boost import *
def blocks(z):
 D,C,T,f=z
 W=C+T
 return D*D,D*W+W*D,W*W
def comm(K,B):return K*B-B*K
def tr(H):return sum(H[j,j] for j in range(H.nrows()))
def connection(n,N,P,R):
 B,U,W=blocks(get(n,N,0,0,R))
 BP,V,Z=blocks(get(n,N,P,0,R))
 delta=V-U
 d=n*len(orbits(N));L=d//n
 K=arb_mat(d,d)
 I=arb_mat(d,d)
 for j in range(d):
  I[j,j]=1
  for i in range(d):
   if i//L!=j//L:K[i,j]=delta[i,j]/(B[j,j]-B[i,i])
   else:assert abs(delta[i,j])<A('1e-30')
 O=(I-K*(A(1)/2)).solve(I+K*(A(1)/2))
 tests=[O.transpose()*O-I,K+K.transpose(),comm(K,B)-delta,BP-B-P**2*I]
 for M in tests:
  for x in M.entries():
   assert x.contains(0) and abs(x)<A('1e-24')
 second=W-Z+comm(K,U)+comm(K,delta)*(A(1)/2)
 assert abs(tr(second)-tr(W-Z))<A('1e-27')
 assert abs(tr(second))>A('1e-12')
 return K,O,second
def read(X,u,c):
 y=bound(X,u,c)
 H=arb_mat(X)
 for j in range(X.nrows()):H[j,j]-=y*y
 v=H.solve(u)
 return y,c*c/(2*(v.transpose()*v)[0,0])
def trial(n,k,P,R):
 N=26
 K,O,Y=connection(n,N,P,R)
 a=1/A(k) if k else A(0)
 D0,H0,V0,f0,v0=ingredients(get(n,N,0,k,R))
 D,H,V,f,v=ingredients(get(n,N,P,k,R))
 x=H*H
 y=O*(f0+v0)+f-f0
 T=2*pole((A(0),A(0),A(P)/2),a)
 for tag in [150,199]:
  m=A(tag)/100
  c=susceptibility(H0,get(n,N,0,k,R)[3],m,True)
  e0,r0=read(H0*H0,f0+v0,c)
  assert e0.contains(m)
  for mode,block in [('rot',x),('two',x+Y)]:
   e,r=read(block,y,c)
   score=(T-e)/((4+A(P)**2).sqrt()-(m*m+A(P)**2).sqrt())
   def gate(x):
    assert abs(x-1)<A('.01') or abs(x-1)>A('.01')
    return int(abs(x-1)<A('.01'))
   print(n,k,R,P,tag,mode,*[b for q in [tr(Y),e,score,r/r0] for b in tick(q)],gate(score),gate(r/r0),sep=',',flush=True)
print('n,k,R,P,m,mode,trLo,trHi,ELo,EHi,SLo,SHi,RLo,RHi,gap,res')
for k in [0,128,64]:
 for P in [2,1,3]:trial(10,k,P,2)
for k in [0,128]:trial(14,k,2,3)
