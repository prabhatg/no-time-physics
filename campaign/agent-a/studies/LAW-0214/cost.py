from scan import A,pi,B,P,pr,MP
import z3 as z
k=(2*pi/3).sqrt()
c=1/(k*pi.sqrt())
m=P/B/c
def response(q):return 1+q*q.exp()*(-q).ei()
def pair(q):return 3+response(4*q)-4*response(q)
def invert(f,y):
 l=A('1e-6');r=A(1)
 for _ in range(70):
  a=(l+r)/2
  if f(a)<y:l=a
  else:r=a
 assert f(l)<y<f(r)
 return l.union(r)
mu=B/P
pr('exponential mean, IR matched s mean, X(4), roots / MP',mu,k*pi.sqrt()/mu,response(4/mu),(mu*invert(lambda q:1-response(q),A(1)/101)).sqrt()/MP,(mu*invert(pair,A('.05'))).sqrt()/MP)
assert response(4/mu)>A('.13')
# E s of initial proposal adjusted to IR, then reciprocal scale gives UV
for shape in [A(3)/2,A(1)]:
 b=m*shape.gamma()/(shape+A('.5')).gamma()
 pr('shape, scale, UV mass',shape,b,2*k/pi.sqrt()/b*(shape-A('.5')).gamma()/shape.gamma())
 if shape>1:pr('finite mean rate fails',1/(b*b*(shape-1)))
for j in [2,4,8,16,32]:
 delta=A(10)**(-j);T=1/delta.sqrt()
 # Conservative bound, sharpened bound and actual clipped cost
 lo=((T/2).log()-2-3*delta*T*T/2)/(2*k*k)
 tight=((T/6).log()-delta*T*T)/(2*k*k)
 hi=((-(-delta).expm1())/delta-(-delta).ei())/(4*k*k)
 peak=1/(4*k*k*delta)
 asym=-delta.log()/(4*k*k)
 pr(str(j)+' conservative, sharpened, clipped mean, peak, leading',lo,tight,hi,peak,asym)
 assert hi>tight>lo and hi<peak and hi<asym+2/(4*k*k)
# certificate for deficiency in r² times Laplace density
for r in [10,20,40]:
 a=1/k
 p=(-k*k*a*a).exp()
 lo=c*p*a*m*m/(r+a*m)
 hi=P/B*(1+r)*A(-r).exp()
 pr(str(r)+' guaranteed deficiency, allowed by photon, contradiction margin',lo,hi,lo-hi)
 assert lo>hi
def check(msg,*args):
 s=z.Solver();s.add(*args);v=s.check();print(msg,v);assert v==z.unsat
x,y,r,t,q,e=z.Reals('x y r t q e')
check('Laplace tangent',x>=0,y>0,r>0,x*x/(r+x)<y*y/(r+y)+y*(2*r+y)/(r+y)**2*(x-y))
check('single atom gap primitive ratio',q>0,t>0,(1+q/t)**2/(1+2*q/t)<q/(2*t))
check('UV double-reading inequality',x>=0,x<=1,2*x/(2-x)-x<x*x/2)
check('shape tail control',x>=0,x<=1,y>=0,y<=1,e>=0,z.Abs(x-y)<=e,2*e<2*x-2*y)
