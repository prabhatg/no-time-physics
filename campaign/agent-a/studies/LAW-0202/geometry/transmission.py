from flint import arb as A, ctx
ctx.prec=115
def down(x):return int((x*10**12).lower().floor().unique_fmpz())
def out(x):
 l=down(x)
 assert -down(-x)<=l+2
 return l
# p dimensionless transverse momenta. Count labels i=−56…56−2*δ, δ=twist/2.
def modes(twist):
 return [(A.pi()*(2*i+twist)/32)**2 for i in range(-56,57-twist)]
def heat(a,b,x):
 m=(a+b)/2;n=(1/a+1/b)/2
 s=sum((-m*p).exp() for p in x)*sum((-n*p).exp() for p in x)
 return s
def hard(a,x):
 S=set()
 for i,p in enumerate(x):
  if a*p>1:continue
  for j,q in enumerate(x):
   r=a*p+q/a
   assert r<1 or r>1
   if r<1:S.add((i,j))
 return S
def read(a,b,x):
 c,d=heat(a,a,x),heat(b,b,x)
 m,n=hard(a,x),hard(b,x)
 return 1-heat(a,b,x)/(c*d).sqrt(),1-len(m&n)/A(len(m)*len(n)).sqrt(),len(m),len(n),len(m&n)
def calc():
 # U=±h/2, a=e^(-2U)
 print('twist2,invh,hard1,hard2,common,lossHard,lossHeat,hardContinuous,heatContinuous')
 for i in range(1,8):
  h=A(1)/2**i
  H=1-4*(-h).exp().atan()/A.pi()
  G=1-1/h.cosh()
  assert H>h/2 and G>h*h*4/10 and G<h*h/2
  for t in [0,1]:
   x=modes(t)
   g,r,m,n,a=read(h.exp(),(-h).exp(),x)
   assert abs(g-G)<A('1e-14') and m==n
   print(t,2**i,m,n,a,*(out(z) for z in [r,g,H,G]),sep=',')
 print('twist2,radialhalf,samples,4k,lossHard,lossHeat,gradient')
 for t in [0,1]:
  x=modes(t)
  for sign in [0,1]:
   for N in [64,128]:
    for k in [1,2]:
     u=[(A.pi()*(k*(2*i+sign))/N).cos()/4 for i in range(N)]
     a=[(-2*y).exp() for y in u]
     # Sum the per-link loss and compare it with the squared gradient.
     grids=[hard(v,x) for v in a]
     heat0=[heat(v,v,x) for v in a]
     T=R=Q=A(0)
     for i in range(N):
      j=i-1
      T+=1-heat(a[i],a[j],x)/(heat0[i]*heat0[j]).sqrt()
      R+=1-len(grids[i]&grids[j])/A(len(grids[i])*len(grids[j])).sqrt()
      Q+=(u[i]-u[j])*(u[i]-u[j])
     assert abs(Q-N*(A.pi()*k/N).sin()**2/8)<A('1e-27')
     assert abs(T/Q-A('.5'))<A('.001')
     print(t,sign,N,k,*(out(v) for v in [R/Q,T/Q,Q]),sep=',',flush=True)
if __name__=='__main__':calc()
