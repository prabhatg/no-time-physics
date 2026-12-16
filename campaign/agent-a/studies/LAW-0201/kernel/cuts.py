from integrals import *
def channels(L,j,u):
 z=1-1/u
 p=A(j)/4
 a=z.sqrt()
 x=(1-u)/(L*L)
 r=a/(1-x)**p
 t=a*z*x.hypgeom_2f1(A(3)/2,p,A(5)/2)
 v=a*z*z*x.hypgeom_2f1(A(3)/2,p,A(7)/2)
 return r,t,v,3*r-t,r-2*t+v
def cross(L,j,i):
 lo=2**20+1;hi=2**21
 def sign(x):
  f=channels(L,j,A(x)/2**20)[i]
  assert abs(f)>0
  return f>0
 assert sign(lo)
 while sign(hi):
  hi*=2
  assert hi<2**60
 while hi-lo>1:
  m=(lo+hi)//2
  if sign(m):lo=m
  else:hi=m
 assert sign(lo) and not sign(hi)
 return lo
print('L,j,fermionU,scalarU,r1,r3,r5,dirac,scalar')
for L in [8,16,64]:
 for j in [5,6,8]:
  u=cross(L,j,3);t=cross(L,j,4)
  c=channels(L,j,A(2*u)/2**20)
  assert c[3]<0
  print(L,j,u,t,*(out(z) for z in c),sep=',')
