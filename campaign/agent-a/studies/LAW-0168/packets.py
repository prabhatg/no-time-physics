"""Outward balls for each frozen trapezoid, including a simultaneous path envelope."""
from flint import ctx,arb as A
ctx.prec=180
D=A('.69991'); O=A('.00009'); B=A('.3')
H=A('2.2e-18'); h=H*A('6.582119569e-16')
eps=3*(A('1.973269804'))**2/(4*A('9.314941e8'))
rho=3*(A('2.435e27')*h)**2
nu=A('4.3e-31')*A('.05')/H
beta=5*eps*h**3*nu/(3*rho)
risk=beta*1100**6*8*A('1e60')
print('beta',beta.str(9),'tail <=',risk.str(9))
assert risk<A('1e-30') and A(1100).log()<8
n=65536
ai=A(1)/1100; da=(1-ai)/n
def functions(i):
 a=ai+i*da
 d=(O+B*a+D*a**4).sqrt()
 return a*a/d,(1/a**2-a**2)/d,1/d
f,g,t=zip(*(functions(i) for i in range(n+1)))
F=[A(0)]
G=[A(0)]*(n+1)
x=dist=A(0)
for i in range(n):
 F.append(F[-1]+da*f[i].union(f[i+1]))
 j=n-1-i
 G[j]=G[j+1]+da*g[j].union(g[j+1])
 # simultaneous cone cross-check
 du=da*t[j+1].union(t[j])
 x+=du*(ai+j*da).union(ai+(j+1)*da)**4*dist.union(dist+du)**3
 dist+=du
x*=4*A.pi()/3
print('cone',x.str(8),'hit',(1-(-x).exp()).str(8),'heat multiplier',F[-1].str(8))
assert x>A('.1290') and x<A('.1292')
def residual(a):
 if a==1:return A(0)
 k=int(((a-ai)/da).lower().floor().unique_fmpz())
 assert k>=0 and k+1<=n and ai+(k+1)*da>a
 return G[k].union(G[k+1])+(a**-4-1)*F[k].union(F[k+1])
obs=[list(map(A,l.split()[1:7])) for l in open('desi.txt') if l[0]!='#']
for r in [8,32,128]:
 for rate in (nu,nu/10000,A(0)):
  U=A(1);X=Y=stat=delta=A(0)
  err=A(0,'3e-30') if rate>0 else A(0)
  b=A(1)+err; inv=1/b.sqrt(); di=-err/(b.sqrt()*(1+b.sqrt()))
  for z,m,s,l,t,c in obs:
   ratio=(1+z)/U
   for _ in range(r.bit_length()-1):ratio=ratio.sqrt()
   for j in range(r):
    u=1+z if j==r-1 else U*ratio
    w=rate*residual(1/u)+err
    e=(B*u**3+O*u**4+D).sqrt()
    E=(e*e+w).sqrt()
    d=w/(e+E)
    X+=(u-U)*(inv+1/e)/2
    Y+=(u-U)*(di-d/(E*e))/2
    inv,di,U=1/e,-d/(E*e),u
   p=e*X; dp=d*X+E*Y
   a=m-l*p; v=s*s+(p*t)**2-2*c*p*s*t
   dn=-l*dp; dv=dp*((2*p+dp)*t*t-2*c*s*t)
   stat+=a*a/v
   delta+=((2*a+dn)*dn*v-a*a*dv)/(v*(v+dv))
  assert stat+delta<12 and abs(delta)<A('.01')
  print(r,rate.str(6),'base',stat.str(11),'shift',delta.str(9))
