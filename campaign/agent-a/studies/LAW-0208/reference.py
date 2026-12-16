"""Second sheet of the separable spectral action. Q is Minkowski s here."""
from flint import arb as A, acb as C, acb_series as S, ctx
from functools import lru_cache
ctx.prec=192
pi=A.pi()
z0=sum((n+4*d)*(A(v)/64).expint(1)/3 for v,n,d in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)])
e2=16*pi**2/z0

def join(x,y):
 assert abs(x-y)<A('1e-22') and (x-y).contains(0),(x,y)
def out(name,*a):
 print(name,*[v.str(14) for v in a],flush=True)
def series(s):
 return S([s,1],prec=2)
def quad(f,b):
 v=C.integral(f,0,b,rel_tol=1e-33,abs_tol=1e-33)
 assert v.real.rad()<A('1e-25') and v.imag.rad()<A('1e-25'),v
 return v
# Independently integrating over one Feynman parameter.
@lru_cache(None)
def triangle(tag,j,k):
 m=A(tag)/100;a=1/A(j);b=1/A(k)
 def f(v,an):
  p=m*m*v
  l=(b*b-a*a)*(1-v)-p
  h=1-b*b*v*(1-v)
  d=(4*m*m*h-l*l).sqrt(analytic=an)
  def atan(z):return ((1+1j*z).log(analytic=an)-(1-1j*z).log(analytic=an))/(2j)
  return 2*(atan((2*p+l)/d)-atan(l/d))/d
 v=quad(f,1)
 assert v.imag.contains(0)
 return v.real
class Cut:
 def __init__(self,a,b,W,U,fermion=False):
  self.a=a;self.b=b;self.W=W;self.fermion=fermion
  y=self.y=((U-a)/(U-b)).sqrt()
  L=self.L=y.atanh()
  u=1-y*y
  self.M0=(a-b)*(y/u-L)
  if not fermion:
   R=(y/u+L)/2
   self.M1=b*self.M0+(a-b)**2*(y/u**2-R)/2
   self.Mm=2*(L-y) if b==0 else 2*(L-(a/b).sqrt()*(y*(b/a).sqrt()).atanh())
 def rho(self,t):
  if t<=self.a:return A(0)
  x=((t-self.a)/(t-self.b)).sqrt()
  return self.W*(t*x if self.fermion else x*(t-self.a)*(t-self.b)**2/t)
 def sigma(self,s,branch):
  a,b,y=self.a,self.b,self.y
  if branch==0: # exact branch point: P(s) vanishes here
   J=2*self.L
  elif branch==2: # below threshold away from a
   h=((a-s)/(s-b)).sqrt()
   J=2*self.L-2*h*(y/h).atan()
  else:
   h=((s-a)/(s-b)).sqrt()
   J=2*self.L+h*(((y-h)/(y+h)).log()+C(0,branch*pi))
  if self.fermion:return self.W*(self.M0+s*J)
  return self.W*(self.M1+(s-a-2*b)*self.M0+a*b*b*self.Mm/s+(s-a)*(s-b)**2*J/s)
 def physical(self,s,power=1):
  # direct dispersive integral away from cut
  a,b=self.a,self.b
  def integrand(v,an):
   r=1-v*v
   if not r.real>0:return C('nan')
   t=(a-b*v*v)/r
   jac=2*(a-b)*v*v/(r*r)
   z=t if self.fermion else (t-a)*(t-b)**2/t
   return self.W*jac*z/((t-s) if power==1 else (t-s)*(t-s))
  return quad(integrand,self.y)
class Model:
 def __init__(self,tag=199,j=2,U=20):
  self.tag=tag;self.j=j;self.U=U
  self.m=m=A(tag)/100;self.n=n=m*m
  self.channels=[Cut(A(4),A(0),1/(8*pi*pi),U,True)]
  for i,(l,h) in enumerate([(j,j),(j,1),(1,1)]):
   v=triangle(tag,l,h);join(v,triangle(tag,h,l))
   c=e2*v/(2*pi**2*4**i)
   self.channels.append(Cut((1/A(l)+1/A(h))**2,(1/A(l)-1/A(h))**2,(1+(i==1))*c*c/(64*pi**2),U))
  self.br=[(1 if n>z.a else 0 if n==z.a else 2) for z in self.channels]
  terms=[z.sigma(series(n),br) for z,br in zip(self.channels,self.br)]
  for w,z in zip(terms,self.channels):join(w[0].imag,pi*z.rho(n))
  self.terms=terms
  self.base=terms[0][0].real
  self.rest=sum(terms)[0].real
  self.d=sum(terms)[1]
  self.free=terms[0][1].real
  self.w0=sum(terms)[0].imag/(m*self.free)
 def components(self,s,side=-1):
  return [z.sigma(series(s),i if i else side) for z,i in zip(self.channels,self.br)]
 def solve(self,sub=True,Z=A(0),side=-1):
  c=self.rest if sub else self.base
  def F(s):return sum(self.components(s,side))-c+Z*(series(s)-self.n)
  start=self.n-C(self.rest-c,self.w0*self.free*self.m)/(self.d+Z)
  s=start.mid()
  for _ in range(10):
   x=F(s)
   assert x[0].is_finite() and abs(x[1])>0
   s=(s-x[0]/x[1]).mid()
  R=A('1e-32')
  ball=s+C(A(0,R),A(0,R))
  assert ball.imag<0
  d=F(s)[1].mid()
  inc=abs(F(s)[0]/d);q=abs(1-F(ball)[1]/d)
  assert q<A('.01') and inc+R*q<R,(inc,q,s)
  assert F(ball)[0].contains(0)
  return ball,F(ball)[1],c
 def validate(self):
  for i,ch in enumerate(self.channels):
   for s in (C(self.n,A('.04')),C(self.n,-A('.04'))):
    br=self.br[i]
    if not br or br==1:br=1 if s.imag>0 else -1
    v=ch.sigma(series(s),br)
    for j in (0,1):join(v[j],ch.physical(s,j+1))
  join(self.free,self.channels[0].physical(self.n,2))
def width(s,P=0):
 E=(s+P*P).sqrt()
 return E.real,-2*E.imag
def run():
 for tag in (150,199):
  for j in (2,4):
   for U in (12,20,36):
    m=Model(tag,j,U)
    print('model',tag,j,U)
    if U==20:m.validate()
    out('c0 c1 free-d Re-d Im-d free-width/gap',m.base,m.rest,m.free,m.d.real,m.d.imag,m.w0/(2-m.m))
    for sub,Z in [(False,A(0)),(True,A(0)),(True,A('.04'))]:
     x,d,c=m.solve(sub,Z)
     e,g=width(x)
     ratio=g/(2-m.m)
     assert ratio<A('.01') or ratio>A('.01')
     out('pole-'+('sub' if sub else 'bare')+'-'+('Z' if Z>0 else '0'),e-m.m,g,ratio,(1/d).real,(1/d).imag)
     if U==20 and sub and Z==0:
      for P in (5,6,8):
       E,G=width(x,P)
       join(E*G,e*g)
       pred=m.m/(m.n+P*P).sqrt()
       out('boost '+str(P),E,G,G/g/pred-1,(E-(m.n+P*P).sqrt())/((A(4)+P*P).sqrt()-(m.n+P*P).sqrt()))
    if 0 in m.br:
     y,d,c=m.solve(side=1)
     out('threshold alternate',*width(y))
if __name__=='__main__':run()
