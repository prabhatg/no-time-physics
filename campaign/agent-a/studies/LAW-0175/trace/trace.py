"""Independent checks of flat-diamond volume correction."""
import sympy as s
from mpmath import mp
import z3 as z

x,y = s.symbols('x y',positive=True)
X,Y = x*x,y*y
Z = X-Y
j = (s.cos(y)-s.cos(x))/Z
def dJ(t): return s.diff(t,x)/(2*x)
def check(t):
    assert s.simplify(s.expand(t))==0
B = 3*(s.sin(x)-x*s.cos(x))/x**3
F = 15*((3-X)*s.sin(x)-3*x*s.cos(x))/x**5
H = -24*dJ(j)
C = 360*dJ(dJ(j))
L = -4*s.diff(x*j,x,2)/x
for residual in (H-12*(x*j-x*s.diff(x*j,x))/x**3, L-H+16*X*dJ(dJ(j)),
                 C*Z-30*(H-B), 30*(B-s.sin(x)/x)-2*X*F,
                 dJ(dJ(dJ(s.cos(x))))+F/120):
    check(residual)
p=sum((-1)**(n+1)*sum(X**(n-1-m)*Y**m for m in range(n))/s.factorial(2*n) for n in range(1,5))
check(360*dJ(dJ(p))-1+(3*X+Y)/56)
print('VERIFIED 6 symbolic reductions')
mp.dps=85
for a,b in [(1,2),(2,1),(2,2),(3,0),(0,3),(0,0),(7,4),(13,11),(5,'5.0001')]:
    u,v=mp.mpf(a),mp.mpf(b)
    def ball(t):
        return 3*(mp.sin(t)-t*mp.cos(t))/t**3 if t else mp.one
    def weight(t):
        return 15*((3-t*t)*mp.sin(t)-3*t*mp.cos(t))/t**5 if t else mp.one
    def avg(f):
        return 4*mp.quad(lambda t:t**3*mp.cos(v*(1-t))*f(u*t),[0,1])
    h,l=avg(ball), avg(mp.sinc)
    w=u*u-v*v
    c=weight(u) if not w else 30*((24*(mp.cos(v)-mp.cos(u))/w-12*mp.sinc(u))/w-ball(u))/w
    e=max(abs(30*(h-mp.sinc(u))-(2*u*u*weight(u)+c*w)),abs(-mp.mpf('7.5')*(l-h)-u*u*c/3))
    assert e<mp.mpf('1e-40')
    print('VERIFIED x,y',a,b,'F,C',mp.nstr(weight(u),12),mp.nstr(c,12))
# If E(n,n)=0 for every null n, the axes and three bisectors suffice.
A=[[z.Real('e%d%d'%(min(i,k),max(i,k))) for k in range(4)] for i in range(4)]
g=[-1,1,1,1]
def quad(t):
    return sum(t[i]*A[i][k]*t[k] for i in range(4) for k in range(4))
solver=z.Solver()
for i in (1,2,3):
    for sg in (-1,1):
        solver.add(quad([1]+[sg*int(i==k) for k in range(1,4)])==0)
    for k in range(i+1,4):
        solver.add(quad([5]+[3*int(i==j)+4*int(k==j) for j in range(1,4)])==0)
solver.add(z.Or(*[A[i][k]!=-A[0][0]*g[i]*int(i==k) for i in range(4) for k in range(i,4)]))
assert solver.check()==z.unsat
print('VERIFIED Z3 null rays force a scalar multiple of the metric')
