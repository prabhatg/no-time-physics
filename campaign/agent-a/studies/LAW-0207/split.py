from pole import *
import z3 as z
t,u,v,w,L,Y,B=z.Reals('t u v w L Y B')
g=z.RealVal('.45115')
n=z.RealVal('3.9601')
h=z.RealVal('0.25')
D=n*(n-1)
def check(name,*args):
 s=z.SolverFor('QF_NRA')
 s.add(*args)
 print(name,s.check(),flush=True)
 if s.check()==z.sat:print(s.model(),flush=True)
 assert s.check()==z.unsat
k=lambda t,u:n*n-2*n*(t+u)+(t-u)**2
# normalized phase derivative on the open interval
check('phase derivative',t>=h,t<=h*2,u>=h,u<=z.RealVal('2.2201'),
      k(t,u)>0,9*(n+u-t)**2*k(t,u)>z.RealVal('2.56')*D**3)
check('low penalty',t>=h,t<=h*2,4*t-1<2*t*(4-g)*(t-h))
check('mixed',2*u>=1,u<=2,
      (u*(4-g))**2*k(h,u)**3 < (z.RealVal('1.03')*(1-u*g))**2*D**3)
check('heavy mixed',u>=2,u*g<=1,
      (2*u*(4-g))**2*k(h,u)**3 < (z.RealVal('1.03')*(1-u*g))**2*D**3)
check('heavy derivative',t>=h,t<=h*2,u>=2,u<=z.RealVal('2.2201'),
      k(t,u)>0,36*(n+u-t)**2*k(t,u)>z.RealVal('2.56')*D**3)
assert triangle.__wrapped__(199,2,1/A(2).sqrt())**2>2*triangle(199,2,2)**2
check('mixed open',u>=h,u*g<=1,u>=z.RealVal('2.2201'))
check('high mass',0<=L,L<=w,w*16<=17,4*L+2*(w-L)>=z.RealVal('4.021875'),
      z.Or(10*L<z.RealVal('8.9')*w, (2-g)*(w-L)>z.RealVal('.06')*L*(4-g)))
check('integrated',w>=L,L>=0,10*L>=z.RealVal('8.9')*w,20*Y<=L,Y>=0,B>=0,B<=z.RealVal('.06')*L,
      L*L+z.RealVal('2.06')*L*B-z.RealVal('3.2')*w*Y<(L+B-2*Y)**2)
check('low mass deficit',w>=L,L>=0,10*L>=z.RealVal('8.9')*w,w*16<=17,
      4*w-8*Y>=z.RealVal('4.021875'),20*Y>L)
gb=z.RealVal('.452')
b=z.RealVal('2.1875')
assert z.is_true(z.simplify((b*(4-gb))**2*k(h,b)**3 < (z.RealVal('1.03')*(1-b*gb))**2*D**3))
print('previous .452 failed at 35/16')
G=A('.45115')
j=(A('4.021875')-G*17/16)/(4-G)
m=A('1.99');n=m*m
Q=4*pi/A('137.036')
for d in (206885238,204502775,204708255,204683811):
 for q in (e2,Q):
  X=(q*triangle(199,2,2)/(2*pi**2))**2*(n*(n-1))**A('1.5')*j**2/(64*pi*m**3*A('.01')*(A(d)/10**9))
  out('global '+str(d),j,q,X)
  assert X>A('.0107') or q<A('.1')
