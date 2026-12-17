"""Coupled parity, action, clock, and charge tests."""
from boxes import Q,Box,pi,root
import z3 as z
def check(label,goal,*extra):
 s=z.Solver()
 s.add(*extra,z.Not(goal))
 x=s.check()
 print(label,x)
 assert x==z.unsat
def exhibit(label,*eqs):
 s=z.Solver()
 s.add(*eqs)
 assert s.check()==z.sat
 print(label,'sat')
m,j,h=z.Ints('cycles kF charge')
check('unit amplitude needs even cycles',m%2==0,m==2*j)
check('odd quotient cannot fix odd determinant',m!=2*j,m==3*(2*h+1))
check('one or three cycles',m!=2*j,z.Or(m==1,m==3))
exhibit('six cycles',m==6,j==3,m==2*j)
a,b,p,q,v,w,k,c,d,e,f,t,g,r=z.Reals('a b p q v w k c d e f t g r')
check('phase-only split',z.And(e==2,g==0),e==2*a,g==b,a==1,b==0)
check('weak subtraction',w-k==d-t+2*j+p-3*g+r-a-b,w==h+2*j+p+d+r,k==h+a+b+3*g+t)
check('curvature ceiling',f<1, f*4*Q('3.14159')**2*2*t<=Q('257.444'),t>=Q('3.2611'))
check('cross-observable',2*(e*v*a)*(e*v*b)==k*a*b,k==2*e*e*v*v)
check('signed null for stalled field',e*v*a==0,e>0,2*e*e*v*v==0)
check('two epoch cancellation',(p*a)**2*q*q==(q*a)**2*p*p)
check('force denominator',r*(2*v*v+v*v*c*(a+b))==2*(v*c)*(v*a-v*b),r*(2+c*(a+b))==2*c*(a-b))
check('matched source',(1+a*a)*(1+b*b)-(1+a*b)**2==(a-b)**2)
check('force gram inequality',(v*v+w*w)*(a*a+b*b)>=(v*a+w*b)**2)
check("counterexample with common charge", (3-2*2+2)**2!=3*2-2**2)
check('force covariance contrast', (1+a*p)-(1+a*q)-(1+b*p)+(1+b*q)==(a-b)*(p-q))
check('common-mode offset',(v+d)-(w+d)==v-w)
exhibit('turn changes response at fixed norm',v==1,w==0,p==0,q==1,v*v+w*w==p*p+q*q,v*v!=p*p)
exhibit('two moving fields track',v==1,w==2,p==2,q==4,v*v*(p*p+q*q)==p*p*(v*v+w*w))
check('four volume sign',p==-q,v>0,v*(p+q)==0)
check('scalar clock branch',z.Or(p==q,p==-q),p*p==q*q)
check('slope pair ideal',8*r*r<=Q('.01'),r>=0,r*r<=Q(1,800))
check('slope pair realistic',8*r*r+2*Q('.05')**2+8*Q('.01')**2<=Q('.01'),r>=0,r*r<=Q(42,80000))
check('fixed-height Hubble drag',e*e<=1/(1-Q('.7')*Q('.01')**2/2),
      a>=1,b>=a-Q('.7')*Q('.01')**2/2,e*e*b==a)
check('quadrature torque derivative',3*d*d*r==2*p*q*d-p**4,3*d*d*r==p*(2*q*d-p**3))
# Exact rational input enclosures from wgc/test.log.
A=Box('257.443243312','257.443243313')
t=A/(60*pi)
F=root(Q(5*(27**2+1)-54,8),2)*15/A
print('d30 t, gs2, f_eff, support',t.show(),(t*t*t/75).show(),F.show(),(1/(A*F)).show())
# exp(-x) via reciprocal Taylor with explicit ratio tail
def small(y):
 u=b=Box(1)
 for i in range(1,41):
  b=b*y/i
  u+=b
 assert y.hi<1
 return 1/(u+Box(0,b.hi/40))
B=small(A/(5*64))
B=Box(Q(B.lo*10**26//1,10**26),Q(-(-B.hi*10**26//1),10**26))
C=Box(1)
for _ in range(64):C*=B
print('degree 36 peak curvature ratio',(C*(36**2*730//4)).show(23))
print('unit phase holomorphic factor',(small(A/(30*16)).lo**16*10**12//1),-(-small(A/(30*16)).hi**16*10**12//1),'e-12')
rho=Q('2.5e-11')
N=root(rho/(Q('2.1')*(75*10**6)**4),2)
print('QCD |N|/f ceiling',N.show(27))
check('QCD tuning',a*a<Q('6.14e-22')**2,a*a*Q('2.1')*(75*10**6)**4<=rho)
# Retain A and match the frozen period f=1 by varying the ratio u=t2/t1.
def norm(u):
 u=Q(u)
 return (29+u)**2*(1+729/u**2+676/(1+u)**2)/(8*A*A)
lo=Q(1);hi=Q(2)
for _ in range(30):
 mid=(lo+hi)/2
 if norm(mid).lo>1:lo=mid
 else:
  assert norm(mid).hi<1
  hi=mid
assert norm(lo).lo>1 and norm(hi).hi<1
U=Box(lo,hi)
T1=A/(2*pi*(29+U));T2=U*T1
print('f=1 bracket u, f2(left), f2(right)',U.show(11),norm(lo).show(11),norm(hi).show(11))
print('t1 t2 g_s^2 at crossing',T1.show(),T2.show(),(T1*T2*(T1+T2)/150).show())
assert 36*2*pi.lo*T1.lo-A.hi>48
check('axes below 1e-14',36**2*730*100**7<4*sum(Q(48**i,__import__('math').factorial(i)) for i in range(80)))
