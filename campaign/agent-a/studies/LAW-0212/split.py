from atom import *
mu=electron*A('206.7682830')
GeV=electron*10**9/me
quarks=[(A(v)*GeV,A(w)/9,3) for v,w in [('.35',4),('.35',1),('.35',1),('1.5',4),('4.8',1),('173',4)]]
visible=[(v,A(1),1) for v in (electron,mu,A('3477.23')*electron)]+quarks
def sample(m,r,k):
 a=4*m*m; g=k/r
 u=(g*a+8+((g*a+8)**2+16*g*a).sqrt())/(2*g)
 return a,u,2*r,-2*r/3
def cost(k,M,g):
 t,d=totals(cut(top,g))
 for idx,(m,r,n) in enumerate(visible+[(M,A(1),k)]):
  a=4*m*m
  v=sample(m,r,g) if idx<len(visible) else (a,a+12/g,A(2),A(0))
  y=(1-a/v[1]).sqrt()
  t+=n*(v[1]*y**3-3*a*(y.atanh()-y))/6
  d+=n*at0(*v)
 return t,d
def best(k,M):
 g=solve(lambda x:B-cost(k,M,x)[0],1,128,115)
 return g,cost(k,M,g)[1]
def lower(k,G):
 T,D=cost(0,electron,G)
 fixed=D+G*(B-T)
 x=A('.98'); C=x*x/(1-x)
 H=A(4000);E=mu**2
 penalty=(H+C)*Z*A.pi()/alpha*3/x**3
 U=4/G
 return (Z-fixed-k*(2*((U/(H*E)).log()-1+H*E/U)+8/A(3)))/penalty
def run():
 for k in range(3,11):
  V=best(k,100*GeV)[1]
  m=(electron*((best(k,electron)[1]-Z)/(4*k)).exp()).mid()
  x,y=m*(1-A('1e-11')),m*(1+A('1e-11'))
  gl,zl=best(k,x);gh,zh=best(k,y)
  assert zl>Z>zh
  M=x.union(y);G=gl.union(gh)
  pr('k M/GeV, g, cap100, dual lower a_mu '+str(k),M/GeV,G,V/Z,lower(k,A(12)))
  v=(1-4*M*M/(4*M*M+12/G)).sqrt()
  L=k*v**3/(3*M*M)
  for probe in (electron,mu):
   up=alpha/A.pi()*probe**2*L/(3*Z)
   dn=up/8*(4*M*M)/(4*M*M+probe**2/2)
   pr('extra VP moment lo hi',dn,up)
  if M>electron:
   slope=totals(cut(top,G))[1]/2+L+sum(n*moment(sample(a,b,G)) for a,b,n in visible)
   pr('binding and new wave ceilings',2*slope*(alpha*electron)**2/Z,8*alpha*electron*k/(Z*M))
 for v,w in [('6.964','3.597'),('7.380','3.550'),('8.380','3.576'),('9.432','3.510'),('9.996','3.497'),('10.330','3.491'),('10.538','3.591')]:
  s=(A(v)*GeV)**2
  R=sum(n*r*(1+2*m*m/s)*(1-4*m*m/s).sqrt() for m,r,n in quarks if s>4*m*m)
  pr('R '+v,R,R/A(w)-1)
if __name__=='__main__':run()
