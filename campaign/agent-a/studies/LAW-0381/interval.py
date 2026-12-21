"""Rigorous step-and-remainder enclosures on nominal inputs. python-flint."""
from flint import arb as A,arb_series as S,ctx
from math import ceil
ctx.prec=148
N=7
ctx.cap=N+1
L=1/(16*A.pi()**2)
def rhs(X,w,o):
 g,r,s,y,H=X
 a,b,c,u=g*g,r*r,s*s,y*y
 bg=g*a*L*(A(41)/10+L*(199*a/50+27*b/10+44*c/5-17*u/10))
 bw=r*b*L*(A(-19+8*w)/6+L*(9*a/10+35*b/6+12*c-3*u/2+64*b/3*w))
 bs=s*c*L*(-7+2*o+L*(11*a/10+9*b/2-26*c-2*u+48*o*c))
 by=y*L*(9*u/2-8*c-9*b/4-17*a/20+L*(
   u*(-12*u-12*H+36*c+225*b/16+393*a/80)+6*H*H-108*c*c-23*b*b/4+
   1187*a*a/600+9*c*b+19*c*a/15-9*b*a/20))
 bh=2*L*(H*(12*H+6*u-9*b/2-9*a/10)-3*u*u+9*b*b/16+27*a*a/400+9*b*a/40+
  L*(H*H*(-156*H-72*u+54*b+54*a/5)+H*u*(-3*u/2+40*c+45*b/4+17*a/4)+
    H*(-73*b*b/16+1887*a*a/400+117*b*a/40)+u*u*(15*u-16*c-4*a/5)+
    u*(-9*b*b/8-171*a*a/200+63*b*a/20)+305*b*b*b/32-3411*a*a*a/4000-
    289*b*b*a/160-1677*b*a*a/800))
 return [bg,bw,bs,by,bh]
def coeff(X,n,w,o):
 Z=[S([x]) for x in X]
 for i in range(1,n+1):
  v=rhs(Z,w,o)
  for z,q in zip(Z,v):z[i]=q[i-1]/i
 return Z
def advance(X,h,w,o):
 box=[x+A('0 +/- .02') for x in X]
 for r in rhs(box,w,o):assert abs(h*r)<A('.0199')
 init=coeff(X,N-1,w,o)
 end=coeff(box,N,w,o)
 return [sum(y[j]*h**j for j in range(N))+z[N]*h**N for y,z in zip(init,end)]
def run(steps):
 d=A('-1.24')
 f=-A(4)/7
 X=[(A('.35830')+A('.00011')*d)*(A(5)/3).sqrt(),A('.64779')+A('.00004')*d,
   A('1.1666')+A('.00314')*f-A('.00046')*d,A('.93690')+A('.00556')*d-A('.00042')*f,
   A('.12604')-A('.00206')*A('.02')-A('.00004')*d]
 start=A('172.1')
 for m,w,o in steps:
  T=(A(m)/start).log()
  n=ceil(float(T)*10)
  for _ in range(n): X=advance(X,T/n,w,o)
  start=A(m)
 return X
for tag,path in [('SM',[('1.22089e19',0,0)]),('WG',[('2.281701e9',0,0),('1.04542e15',1,0),('1.22089e19',1,1)])]:
 X=run(path)
 print(tag,'UV g1 g2 g3 y lambda',*[x.str(8) for x in X])
 a,b,c=[1/x**2 for x in X[:3]]
 if tag=='SM':
  assert c-a>A('1.56') and c-a<A('1.58')
 else:
  assert abs(b-4*a/3)<A('.000001') and abs(c-3*a/2)<A('.000001')
  print('both |K residuals| below 1e-6 at rounded fitted thresholds')
