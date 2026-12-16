"""First violations. Independent positive Gauss series bounds, exact rational inputs."""
from flint import arb as A,ctx
ctx.prec=140
def value(L,j,u,n):
 z=(u-1)/(u-1+L*L)
 t=A(1);r=t
 for k in range(n):
  t=t*z*(4*k+j)/(4*k+10)
  r+=t
 return (r+A(0,1)*t*z/(1-z))*(1-1/u)
def first(L,j,target):
 scale=2**20
 a,b=scale,scale*(1+L*L*(8 if target>1 else 1))
 def safe(x):
  u=A(x)/scale
  for n in (10,50,300,700):
   q=value(L,j,u,n)
   if q<target:return True
   if q>target:return False
  raise AssertionError
 assert safe(a) and not safe(b)
 while b-a>1:
  c=(a+b)//2
  if safe(c):a=c
  else:b=c
 if target==1:
  r=A(a)/scale-1
  assert r*r*j*2 < 20*(L*L+r)
  r=A(b)/scale-1
  assert r*r*j*2 > 20*L*L
 return a
for L in [8,16,64]:
 for j in [5,6,8]:
  print(L,j,first(L,j,A(1)),first(L,j,A(9)/5))
