"""Certified first singular value by positive leading minors and a negative determinant."""
from flint import arb as A,ctx
ctx.prec=500
scale=10**60
def key(n,p):
 a=A.pi()/8;t=p*a
 b=A(1)/2+1-t.cos()
 s=t.sin()
 def sign(z):
  y=b*b-z
  old,x=A(1),y
  changes=0
  for j in range(n):
   assert x>0 or x<0
   if (old>0)!=(x>0):changes+=1
   old,x=x,(1+y)*x-b*b*old
  return changes
 l=0;r=int(((b**(2*n))*scale).ceil().unique_fmpz())
 assert b<1 and sign(0)==0 and sign(A(r)/scale)>0
 while r>l+1:
  j=(l+r)//2
  if sign(A(j)/scale)==0:l=j
  else:r=j
 assert sign(A(l)/scale)==0 and sign(A(r)/scale)==1
 def weights(z):
  v=[A(1),(b*b-z)/b]
  for j in range(n-2):
   v.append((1+b*b-z)*v[-1]/b-v[-2])
  return [x*x/sum(y*y for y in v) for x in v]
 z=A(l+r)/(2*scale)+A(0,1)/scale
 w=weights(z)
 assert all(x>0 for x in w)
 assert w[0]>w[-1]
 return l,z,(s*s+z).sqrt()/a,w[0],w[-1]
def out(x):
 u=10**17
 l=int((x*u).lower().floor().unique_fmpz())
 r=int((x*u).upper().ceil().unique_fmpz())
 assert r-l==1
 return l
print('N,4P,lambda,E,first,last,speed,pass')
for n in [4,8,16,32,48]:
 for p in [A(0),A(1)/4,A(1),A(2)]:
  j,z,e,w,h=key(n,p)
  if p>0:
   c=((e-e0)*(e+e0)).sqrt()/p
   assert abs(c-1)>A('.01') or abs(c-1)<A('.01')
   status=abs(c-1)<A('.01')
  else:
   e0=e;c=None;status=e<A('.0025')
  print(n,int(float(p*4)),j,out(e),out(w),out(h),out(c) if c else '-',int(status),sep=',')
