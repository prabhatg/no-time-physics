# Validated ODE via residual times energy monotonicity.
from flint import arb as A,ctx
ctx.prec=240
N=32
def critical(label,kind,G):
 g=A(G);a=A(0);end=A(24 if kind else 7)
 u=A(0);v=A(1);err=A(0);drift=A(0);safe=True;count=0
 while a<end:
  h=min(A(1)/32,end-a)
  if kind and a>0:h=min(h,a/4)
  c=(-a if kind else -a*a).exp()
  p=-h if kind else -2*a*h
  q=A(0) if kind else -h*h
  f=[A(1),p]
  for j in range(2,N+1):f.append((p*f[-1]+2*q*f[-2])/j)
  # exp(p*z+q*z²) analytic, Cauchy on |z|=8
  rem=(8*abs(p)+64*abs(q)).exp()/(7*8**N)
  U=[u,h*v]
  def term(j):
   return g*c*h*h*sum(f[j-l]*U[l] for l in range(max(0,j-N),min(j,len(U)-1)+1))
  for j in range(N-1):
   if not kind: w=-term(j)
   elif a>0:w=(-term(j)-h*j*(j+1)*U[j+1])/a
   else:w=-term(j+1)/h
   U.append(w/((j+2)*(j+1)))
  # residual of the chosen exact polynomial (interval coefficients enclose it)
  rem*=g*c*h*h*sum(abs(x) for x in U)
  rem+=sum(abs(term(j)) for j in range(N-1+int(kind and a==0),2*N+1))
  if kind and a>0:rem+=h*N*(N-1)*abs(U[N])
  if kind:rem/=a if a>0 else h
  # for a=0, U has no constant, so the analytic remainder also divides by z
  uu=sum(U);vv=sum(j*w for j,w in enumerate(U))/h
  b=a+h
  V=(-b if kind else -b*b).exp()/(b if kind else 1)
  if not v-err>g*h*c*(1 if kind else b):safe=False
  drift=(drift+abs(uu-uu.mid())).upper()
  err=(err+rem/h+abs(uu-uu.mid())*(g*V).sqrt()+abs(vv-vv.mid())).upper()
  u=uu.mid();v=vv.mid();a=b;count+=1
 U=u+A(0,(err*a+drift).upper());V=v+A(0,err)
 print(label,count,'u du accumulated error',*(x.str(12) for x in (U,V,err)))
 assert U>0 and err<A('1e-8')
 if V>0:
  assert safe and V>g*((-a).exp() if kind else (-a*a).exp()/2)
  print('positive comparison globally')
 else:
  assert V<0
  length=A(10**6)
  n=a**3/3+U**2*length/3
  r=(U*V+U**2/length)/n
  assert r<0
  print('compact trial dimensionless upper',r.str(12))
  return r.upper()
def run():
 for label,k,small,big in [('Gaussian',0,'2.68','2.69'),('Yukawa',1,'1.677','1.69')]:
  critical(label,k,small)
  assert critical(label,k,big)<A('-1e-11')
if __name__=='__main__':run()
