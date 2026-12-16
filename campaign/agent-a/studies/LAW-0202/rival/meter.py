from model import *
def tickceil(x):return int(x.ceil().unique_fmpz())
def gap(x,y):return 1-(x*y).sqrt()-((1-x)*(1-y)).sqrt()
def bb(r):
 k=1-r
 lower=tickceil(A('.19').log()/(2*k.log()))
 upper=tickceil(A('.05').log()/k.log())
 assert k**(2*(lower-1))>A('.19') and k**upper<A('.05')
 return lower,upper
for R in [0,1]:
 ans={}
 for p in range(2,5):
  X=matrix(0,p);Y=matrix(1,p)
  x=y=[A(1)]+[A(0)]*5
  for n in range(1,301):
   x=step(X,x);y=step(Y,y)
   t=(-h*(1+R)*n).exp()
   u,v=x[0]*t,y[0]*t
   assert 0<u<1 and 0<v<1
   if n<7:assert (u-v).contains(0)
   if n==7:
    assert ((v-u)/t-L**6*(kappa(0,p)-kappa(1,p))).contains(0) and v>u
    print('first',R,p,n,*ticks(v-u,10**18),*bb(gap(u,v)))
   if n>=7: ans[p,n]=gap(u,v)
 for label,P in [('P2',[2]),('all',[2,3,4])]:
  test={k:r for k,r in ans.items() if k[0] in P}
  best=max(test,key=test.get)
  r=test[best]
  assert all(r>v for k,v in test.items() if k!=best)
  assert (-301*h*(1+R)).exp()<r
  print(label,R,*best,*ticks(r,10**18),*bb(r))
# Information from exact moment matching against a band-limited baseline.
A2=1-kappa(0,2)
b2=eigen(1,2)[0]
for d in [3,4,5,6,8,12,16,32,64]:
 y=1+(b2-A2)/(2*L)
 bound=1/(d*y.acosh()).cosh()**2
 print('chebyshev',d,*ticks(bound,10**18))
# Ratio slope envelope at fixed minimum overlap .01. Ideal informed reference.
for p in [1,2]:
 delta=(A(p*p)+1).sqrt()-1
 for t in [1,4,16,64]:
  err=A(100).log()/t/delta
  req=(-A('.01')*t*delta).exp()
  print('relative',p,t,*ticks(err),*ticks(req))
 print('minimum duration',p,tickceil(A(100).log()/(A('.01')*delta)))
# Verify ratio differences in the actual ambiguous models.
for p in [1,2]:
 for i in [0,1]:
  X=matrix(i,p);D=matrix(i,0)
  x=y=[A(1)]+[A(0)]*5
  for n in range(1,513):
   x=step(X,x);y=step(D,y)
   if n in [8,32,128,512]:
    ratio=x[0]/y[0]
    pred=-ratio.log()/(n*h)
    truth=eigen(i,p)[1]-1
    assert abs(pred-truth)<A(100).log()/(n*h)
    print('slope',p,i,n//8,*ticks(pred),*ticks((pred-truth)/truth))
