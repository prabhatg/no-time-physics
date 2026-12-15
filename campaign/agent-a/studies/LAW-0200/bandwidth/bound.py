from flint import arb as A,ctx
from itertools import product
ctx.prec=120
def ticks(x):
 a=(x*10**7).floor().unique_fmpz()
 assert a is not None
 return int(a)
for W in [8,12,16,24,32,48,64]:
 a=2*A.pi()/W;V=(2*A.pi())**3
 r=range(1+W//2);m=[1 if i in (0,W//2) else 2 for i in r]
 def w(i):return (3*(2+a.cosh())/(2+(i*a).cos())-2).acosh()/a
 f=[w(i)**2-1 for i in range(W)]
 k=[(2*(a*i/2).sin()/a)**2 for i in r]
 d=[2*w(i)*(2+(a*w(i)).cosh())*(a*i).sin()/((2+(a*i).cos())*(a*w(i)).sinh()) for i in r]
 C0=Z=A(0);U=[A(0) for i in range(W)]
 sites=list(product(r,repeat=3))
 for i,j,l in sites:
  t=1+f[j]+f[l]
  x=(t+f[i]).sqrt()
  v=m[j]*m[l]/V
  C0+=v*m[i]*d[i]**2/(4*x**3)
  for p in ([i] if m[i]==1 else [i,W-i]):
   U[p]+=v/x
   y=(t+f[(p+1)%W]).sqrt()
   Z+=v*(x-y)*(x-y)/(2*x*y*(x+y)*k[1])
 mag=A(235164)/10**8*a*a*sum(U)
 C=[C0]+[sum(U[i]*(f[(i+j)%W]-f[i]) for i in range(W))/k[j] for j in r[1:]]
 assert all(b>0 for b in C)
 S=[a*(2+a.cosh())/(3*a.sinh())]+[f[i]/k[i] for i in r[1:]]
 caps=[n*A(99).sqrt() for n in [2,4]]
 cost=[A(0),A(0)];slope=A(0)
 for i,j,l in sites[1:]:
  D=k[i]+k[j]+k[l]
  h=C[i]+mag*D
  den=1-mag*sum(k[p]/(C[p]+mag*D) for p in (i,j,l))
  assert den>0
  diag=1/h+mag*k[i]/(h*h*den)
  weight=Z/(16*V)*m[i]*m[j]*m[l]*S[i]*diag
  y=(1+f[i]+f[j]+f[l]).sqrt()
  slope+=weight
  for t,o in enumerate(caps):cost[t]+=3*weight*o*o/(o+y)
 print(W,ticks(slope),*(ticks(x) for x in cost),flush=True)
