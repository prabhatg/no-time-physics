from mean import F,h,coeff
from scan import *
import magnetic
k=(2*pi/3).sqrt()
c=h/(2*k**2)
s=P/(B*c)
n=1/s**2
old=A('.1255112985611','3e-13')
pr('IR coefficient from mean, survival, photon',-coeff[0][0]/16,c,P/B)
assert (-coeff[0][0]/16-c).contains(0)
pr('s, n_eff, k-scale in MP, implied rho if full UV equality',s,n,1/(s.sqrt()*MP),B*h/s)
for eps in (A(1),A(1)/2,A(1)/4):
 pr('retention, required microscopic n',eps,n/eps)
C1=A('.065203837921548','1e-13')
D1=A('.15678529349682','1e-13')
p=C1/s.sqrt();v=D1/s.sqrt()
q=(p/A('1.01'))**2
m=A(100)/101
def jensen(x,r):return x/(r+(1-r)*x)
lo=jensen(m,4/q)
pr('order roots in MP, relaxed q, minimum Xg(4), excess over allowed upper',p/MP,v/MP,q,lo,lo-A('1.01')*old)
assert lo>A('1.01')*old
pr('order X(4)',1/F(4*s))
# LAW-0213/species/bounds.py with identical input intervals
l=A('.12628076171');r=A('.12628076172')
a=A('1.90506925657');b=A('1.90506925659')
def rapid(x,y):return magnetic.balance(18,x,y)[1][-1][-1][3]
H=rapid(l,a).union(rapid(r,b))
def heavy(U,G):
 out=[]
 for count,x in [(52,G),(18,H)]:
  beta=x.lower().tanh().union(x.upper().tanh())
  out.append((U*(1-beta*beta),U,beta,x,A(count)/6,A(0)))
 return out
def total(U):
 return vis(U)[3]+heavy(U,a.union(b))
def shear(U):
 return sum(u*parts(v,x,j,d)[0] for _,u,v,x,j,d in total(U))-L
assert shear(l)<0<shear(r)
rows=total(l.union(r))
rho=P/2+sum(u*u*parts(y,x,j,d)[1] for _,u,y,x,j,d in rows)
pr('91-group rho, n/rho, inherited mismatch factor, UV coeff',rho,n/rho,(n/rho).sqrt().sqrt(),rho/B)
def wave(z):
 # all t supports change monotonically with visible top
 extra=rows[-2:]
 x=J(z.lower(),vis(r)[3]+extra)
 y=J(z.upper(),vis(l)[3]+extra)
 return 1-z*x.union(y)/B
def pair(z):return 3+wave(4*z)-4*wave(z)
for z in [p*p,v*v,A(4)]:pr('91-group Q, X, paired',z,wave(z),pair(z))
def root(f,g):
 u=A('1e-7');w=A(1)
 for i in range(48):
  x=(u+w)/2
  if f(x*x)>g:w=x
  elif f(x*x)<g:u=x
  else:break
 assert f(u*u)<g<f(w*w)
 return u.union(w)
one=root(lambda z:1-wave(z),1-m)
two=root(pair,A('.05'))
pr('91-group gravity roots/MP, matched order ratios, inherited ratio',one/MP,two/MP,p/one,v/two,p/two)
assert p/one>A('1.01') and v/two>A('1.01') and p/two>A('1.01')
for i in [1,2,4,8,16,32]:
 z=A(i)
 x=1/F(z);y=1/F(2*z)
 pr('Q*s, X, double, below Jensen, relaxed defect',z,x,y,jensen(x,A(2))-y,x*x-2*(2*y-x))
assert x*x>2*(2*y-x)
