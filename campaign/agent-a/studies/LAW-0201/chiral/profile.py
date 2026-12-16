from flint import arb as A,ctx
ctx.prec=180
def tick(x):return int((x*10**10).floor().unique_fmpz())
p=A.pi();a=p/8
theta=2*(a/800).asin()
alpha=A(1)/100
def point(n):
 k=theta/2
 d=theta.sin()*(n*theta).sin()
 # F^T (L-lambda)^-1 F for endpoints
 return (-(1+alpha*alpha)*k.cos()*((n-A('.5'))*theta).cos()+2*alpha*k.cos()**2)/d
for n in range(2,3200):
 z=point(n)
 assert n*theta<p
 if z>0:
  print('endpoint first positive',n,tick(point(n-1)),tick(z));break
 assert z<0
else:raise AssertionError
def surface(n):
 # Infinite-face normalized probability differs from actual by < 16 * (1/2)^N in l1
 assert n>=1500 and n*theta<p
 d=theta.sin()*(n*theta).sin()
 t=[((A(j)+A('.5'))*theta).cos() for j in range(n)]
 v=[A(1)/4**j for j in range(128)]
 w=[3*y/4 for y in v]
 c=sum(w[i]*t[i] for i in range(128))
 h=A(0);acc=A(0)
 for i,x in enumerate(w):
  h+=x*t[n-i-1]*(2*acc+x*t[i])
  acc+=x*t[i]
 err=16*A(1)/2**n+A(1)/4**128
 S=(-(1+alpha*alpha)*h+2*alpha*c*c)/d+A(0,1)*8*err/d
 # response to l and norm of A^-1F used below
 response=(-c*c+alpha*h)/d+A(0,1)*8*err/d
 return S,response
for i in range(n,n+20):
 S,r=surface(i)
 print('surface',i,tick(S),tick(r))
 if S>0:
  print('first standing mass',tick(2*(p/(2*i)).sin()/a))
  break
 assert S<0
