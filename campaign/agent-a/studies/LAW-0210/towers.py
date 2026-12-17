from joint import *
ctx.prec=1024
def addtail(i):
 # n>=40 geometric enclosure. i=0 (shear), 1 (also rate).
 v=A(0);z=A(0);rate=A(0);pieces=[]
 for n in range(40):
  a=A(4)**n;N=A(2)**((1+3*i)*n)
  h=a**(-A('.64')-i)/10
  y=(h/(1+h)).sqrt()
  t=N*a*((1+h)*y**3-3*(y.atanh()-y))/6
  d=N*4*(y.atanh()-y)
  assert t>0 and d>0
  v+=t;z+=d;rate+=t*a*A(1).union(1+h)
  pieces.append((a,y,N))
 def tail(c,gamma,r):
  f=A(4)**(-gamma)
  return c*f**40/(1-f)*A(1).union((1+A(4)**(-40*(A('.64')+i))/10)**(-r))
 v+=tail(A('.1')**A('2.5')/15,A('.1')+i,A('1.5'))
 z+=tail(A(4)/3*A('.1')**A('1.5'),A('.46'),A('1.5'))
 if i:rate+=tail(A('.1')**A('2.5')/15,A('.1'),A('.5'))
 def extra(Q):
  val=A(0)
  for a,y,N in pieces:
   h=(1+a/Q).sqrt()
   f=2*y.atanh()-2*h*(y/h).atanh()
   val+=N*((1+a/Q)*f-2*a/Q*(y.atanh()-y))/6
  return val+A(0).union(B/4**40)
 return v,z,rate,extra
def mass(v=A(0),z=A(0)):
 def opt(M):
  g=solve(lambda x:B-v-score(5,M,x,True)[0],1,128,60 if v>A(".001") else 91)
  return g,score(5,M,g,True)[1]+z
 m=(electron*((opt(electron)[1]-Z)/20).exp()).mid()
 l=m*(1-A('1e-15'));h=m*(1+A('1e-15'))
 gl,zl=opt(l);gh,zh=opt(h)
 assert zl>Z>zh
 return l.union(h),gl.union(gh),zl-Z,zh-Z
def base(M,g):
 # moments for the log matched original massive rows
 R=[]
 for j,(a,s,d) in enumerate(rows):
  R.append((A(a),top(j,g),A(2*d),A(s-2*d-(62 if j==2 else 0))/3))
 for m,r,n in visible:
  a,u,c,d=sample(m,r,g)
  R.append((a,u,n*c,n*d))
 R.append((4*M*M,4*M*M+12/g,A(10),A(0)))
 return R
def go(i):
 v,z,rate,extra=addtail(i)
 M,g,l,h=mass(v,z)
 print('tail',i)
 pr('stress z rate (first 40 only when i=0)',v,z,rate)
 pr('mass GeV g fit margins',M/GeV,g,l,h)
 def cross2(paired):
  def gate(x):
   Q=(x*MP)**2
   X=lambda q:shear(5,M,g,q)-q*extra(q.lower()).union(extra(q.upper()))/B
   u=X(Q);w=X(4*Q)
   return w-4*u+3-A('.05') if paired else (u-w)/(u+w)-A('.01')
  l=A('.01');h=A('.2')
  for n in range(42):
   x=(l+h)/2
   y=gate(x)
   if y>0:h=x
   elif y<0:l=x
   else:break
  assert gate(l)<0<gate(h)
  return l.union(h)
 pr('relative and paired k/MP',cross2(False),cross2(True))
 R=base(M,g)
 assert (sum(at0(*spec) for spec in R)+z).overlaps(Z)
 L=(sum(moment(spec) for spec in R)+z)/Z
 Y=charge(5,M,g,GeV**2,True)-1 # omitted positive tail gives upper bound
 Jmin=A(4)/3*A('.1')**A('1.5')/A('1.1').sqrt()
 # k in [2^n,2^(n+1)], QD >=1. D <=5.1Z/Jmin/a^(.54)
 high=A('5.1')*Z/Jmin/(1-A(4)**(-A('.04')))
 # ∫(D-1/Q)dk up to electron, GeV, 1 then rest
 S=2/pi*(L*electron+Y/electron+2*Z/(z*GeV)+high)
 c=4*alpha*electron*S/A(1).exp()
 pr('m²L Y upper mS upper Hardy binding upper',L*electron**2,Y,S*electron,c,c/(1-c))
 X=10**8*GeV
 Y2=charge(5,M,g,X**2,True)-1
 K=(Y/L).sqrt();assert K<GeV<X<1
 S=2/pi*(L*K+Y/K+Y2/GeV+2*Z/(z*X)+high)
 c=4*alpha*electron*S/A(1).exp()
 pr('refined K/m Y2 mS c binding upper',K/electron,Y2,S*electron,c,c/(1-c))
 assert c<A(1)/101
if __name__=='__main__':
 go(0);go(1)
