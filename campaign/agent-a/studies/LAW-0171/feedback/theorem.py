"""Symbolic trace identities and enclosure of Brownian obstruction."""
from flint import ctx, arb as A
import z3
ctx.prec=160
y,p,r,x,chi,d,w,dw,dx,dd,c,b,h,k = z3.Reals("y p r x chi d w dw dx dd c b h k")
def check(name,eq,*conds):
 s=z3.Solver()
 s.add(*conds,eq)
 assert s.check()==z3.unsat
 print(name,'unsat')
check('conservation', 2*y*2*(1+chi-y**2)+3*y*(r+p)!=0, 3*p==r-4*(1+chi), r==y*y)
check('partial integration', 2*w*x*chi!=w*x*dd+4*w*x*d+2*w*x*d**2,
      y==1+d,dd==2*(1+chi-y*y))
check('transfer determinant', (c+y*b)**2*k-(k*b+y*c)**2!=k-y*y,c*c-k*b*b==1)
check('HT constant trajectory', 2*(1+chi-y*y)!=0, y*y==1+chi)
U=A('0.7262260397'); D=A(1)/2; pi=A.pi()
def X(u):
 z=(-u).exp()
 return 4*pi/3*(u-A(11)/6+3*z-3*z*z/2+z**3/3)
def cov(r):
 return 2*X(U-r)*(D/3-r/2+r**3/(6*D**2))
n=8192
step=D/n
vlow=sum(cov(j*step) for j in range(1,n+1))*step
vhigh=vlow+step*(cov(0)-cov(D))
print('X(U), fixed bracket lower and upper',X(U).str(11),vlow.str(11),vhigh.str(11))
def bound(e):
 fac=(3*D*e).exp()
 B=3*X(U)*fac*D*(e*(A(4)/3+1/D+1/(4*D**2)).sqrt()+4*e**2)
 a=vlow/fac; b=vhigh*fac
 s=A(0); g=A(0)
 for j in range(1,81):
  upper=A(j)/16
  G=(upper/A(2).sqrt()).erf()
  s+=((B+upper*(b-a).sqrt())/(2*a).sqrt()).erfc()*(G-g)
  g=G
 return B,s
rms=A(0)
for j in range(1,31):
 B,P=bound(A(j)/100)
 if j in (5,10,20,30):
  print('e, permitted |A|, lower probability',j*.01,B.str(10),P.str(10))
 rms+=A(2*j-1)/10000*P
print('lower RMS of loss capped at .3', rms.sqrt().str(10))
