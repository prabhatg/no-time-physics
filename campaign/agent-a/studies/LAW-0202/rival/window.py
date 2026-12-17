from model import *
for p in [1,2]:
 for i in [0,1]:
  X=matrix(i,p);D=matrix(i,0)
  x=y=[A(1)]+[A(0)]*5
  data={}
  for n in range(1,1025):
   x=step(X,x);y=step(D,y)
   data[n]=x[0]/y[0]
  for T in [1,4,16,64]:
   est=(data[8*T]/data[16*T]).log()/T
   exact=eigen(i,p)[1]-1
   e=(est-exact)/exact
   assert abs(e)<A('.01') or abs(e)>A('.01')
   print('double',p,i,T,*ticks(est),*ticks(e),int(abs(e)<A('.01')))
# A uniform vector supported in the last d sites gives a Rayleigh lower bound.
d=512
u,v=kappa(0,2),kappa(1,2)
x=1-v-L/d
assert 1-u<x
E=1-x.log()/h
z=1+(x-(1-u))/(2*L)
upper=1/(d*z.acosh()).cosh()**2
assert E<A('1.85') and upper<A('1e-240')
print('deep',d,'energy ceiling',*ticks(E),'log10 overlap ceiling',*ticks(upper.log()/A(10).log()))
# For the deep comparator the visible moments equal those of its first layers.
# Weighted walk counts that cannot return to zero in time may be discarded.
def records(n,k):
 u={0:A(1)}
 q={}
 for step in range(1,n+1):
  u={j:(1-k-(2 if j else 1)*L)*u.get(j,0)+L*(u.get(j-1,0)+u.get(j+1,0)) for j in range(1+min(step,n-step))}
  if step in [8,16,32,64,128,256,512,1024]:q[step]=u[0]
 return q
r=records(1024,A(0))
for p in [1,2]:
 m=records(1024,kappa(0,p))
 for T in [1,4,16,64]:
  n=T*8
  E=(m[n]*r[2*n]/(r[n]*m[2*n])).log()/T
  err=E/((A(p*p)+1).sqrt()-1)-1
  assert abs(err)<A(".01")
  print('deep compare',p,T,*ticks(E),*ticks(err))
