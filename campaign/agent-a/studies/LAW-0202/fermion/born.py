from model import *
def check(n,N,P):
 L=len(orbits(N))
 B,X,Y,f=construct(n,N,A(P),A(0));H,U,V,g=construct(n,N,A(0),A(0))
 W=X+Y;Q=U+V;count=0;off=A(0)
 for i in range(n*L):
  assert (f[i,0]*f[i,0]*B[i,i]-g[i,0]*g[i,0]*H[i,i]).contains(0)
  for j in range(i+1):
   x=abs((B[i,i]+B[j,j])*W[i,j]-(H[i,i]+H[j,j])*Q[i,j])
   if i//L==j//L:
    assert x.contains(0) and x.upper()<A('1e-30'),(x,i,j,P)
    count+=1
   elif x>off:off=x
 assert off>0
 print(n,N,P,count,int((off*10**9).floor().unique_fmpz()))
for p in [1,2,3]:
 check(6,14,p)
