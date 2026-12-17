from evolve import *
from fractions import Fraction as F
# Reproduce the proposed hub coefficient failure against the independently varied trace.
import evolve
evolve.fac*=3
try:state(m.mpf('1e-8'),0,0)
except AssertionError:print("rejected factor-three hub")
else:raise AssertionError()
evolve.fac/=3
# Large symmetric proportional vacuum root
c=m.mpf('.05')/p-3
y=m.findroot(lambda u:2*fac*(u**3-1)-3*u-c*u*u, c/(2*fac)+1)
x=2*fac*(y**3-1)
print("additional equal vacuum branch, y x R/s",fmt([y,x,4*x/y**2]))
assert abs(4*x/y**2-4*m.mpf('.05')/p-12*(1/y-1)) < m.mpf('1e-45')
# Rational inverse design. Solve exact first derivatives at a radiation event
P=F('.0086543123993')
A=P/(1-2*P)
Y=[F(1),F('1.003')]
X=A*sum(y**3-1 for y in Y)
U=[X+3*y*y-3*y for y in Y]
E=[P*u*y*y for u,y in zip(U,Y)]
J=[6*y-3+2*u/y for y,u in zip(Y,U)]
B=[3*A*y*y for y in Y]
xp=-4*sum(b*u/j for b,u,j in zip(B,U,J))/(1+sum(b/j for b,j in zip(B,J)))
N=[y-(4*u+xp)/j for y,j,u in zip(Y,J,U)]
def show(label,data):
 print(label, *[str(q) for q in data])
 print('decimal',*[float(q) for q in data])
R=[(4*X+xp+2*X*(h/y-1))/(y*h) for y,h in zip(Y,N)]
assert min(N+E+[X])>0
assert 4*X+xp==A*sum(y**3+3*h*y*y-4 for y,h in zip(Y,N))
assert R==[3*(1/h+3/y-4) for h,y in zip(N,Y)]
assert R[0]>0 and R[1]<0
for l,d in [('e',E),('x xp',[X,xp]),('N',N),('R/s',R)]:show(l,d)
for n in (3,4):
 for f in map(m.mpf,['.84375','1']):
    e=m.mpf('1e-8')
    u=state(e,f,n)
    expected=n*(2-n)*f*(1-2*f)/(3*p)
    assert abs((u[8]-4+n)/(e*expected)-1)<.01
    print('first correction',n,f,fmt([expected,(u[8]-4+n)/e]))
