from flint import arb as A, acb as C, ctx
import math, z3 as z
from fractions import Fraction as F
ctx.prec=210
def show(t,*l):print(t,*[x.str(13) if isinstance(x,A) else x for x in l])
def test(tag,*cons):
    s=z.SolverFor('QF_NRA')
    s.add(*cons)
    assert s.check()==z.unsat
    print(tag,'unsat')
a,b,c,d,x,y=z.Reals('a b c d x y')
test('scalar denominator scaling',d>0,c>0,a/c<=b, a/(c*d)>b/d)
test('gauge ghost minus two complex scalar weights', (4-6)*z.Q(1,2)-1!=-2)
test('Dirac derivative budget', a>z.Q(387,1000),b>z.Q(-63,10000),a/55+b<=0)
test('vector pole',a>0,b>0,c>0, d>0,d*c<a+b,(a+b)/d<=c)
goal=A('.44392331348')
v=A(2).sqrt()/2
def anti(x):return x-4*x**3/3+5*x**5/5-2*x**7/7
pos=anti(v);neg=anti(A(1))-pos
show('positive and negative derivative weights',pos,neg)
assert pos>A('.387') and neg>A('-.0063') and A(4).exp()<55
floor=A(1)/5*(3-4*(-A(16)/25).exp())
show('large-time Dirac floor',floor)
assert floor>A('.14')
def wt(i,n):
    # Integral of z², 1−2z² or z²−2 over a^n, last plus n/2 ∫a^(n−1)
    def beta(k):return F(math.factorial(k)**2,math.factorial(2*k+1))
    f=beta(n);t=f/(2*n+3)
    return [t,f-2*t,t-2*f+F(n,2)*beta(n-1)][i]
def massless(i):
    s=F(0)
    for n in range(2,26):
        term=wt(i,n)*(-1)**n*(1-4*F(1,4)**n)/(math.factorial(n)*(n-1))
        s+=term
    return A(str(wt(i,1)))*A(4).log()-A(str(s))+A(0,'1e-23')
s,d,g=map(massless,range(3))
show('massless N scalar, Dirac, vector',s,d,g)
show('actual scalar, Dirac max and old upper bounds',3*s,3*d,A(4).log()/10,3*A(4).log()/10)
assert d<A('.14') and 3*d<goal*A('.99')
xi=A('.1146196')
show('B xi, achieved max, required xi, shift',xi,3*s/(1-6*xi),(1-3*s/goal)/6,-6*s/goal)
def J(x):
    return (-x).exp()+x*(-x).ei()
def A0(i,t,Q):
    def fn(z,analytic):
        a=(1-z*z)/4
        x=t+Q*a
        if not x.real>0:return C('nan')
        u=x.expint(1)
        j=(-x).exp()-x*u
        if i==0:return z*z*j
        if i==1:return (1-2*z*z)*j
        return (z*z-2)*j+J(t)-Q*u/2
    u=C.integral(fn,0,1,abs_tol=1e-25,rel_tol=1e-25)
    assert u.imag.contains(0) and u.real.rad()<A('1e-15')
    return u.real
for i in range(3):
    t=A('1e-10')
    m=A0(i,t,A(1))-4*A0(i,t,A(1)/4)+[1,1,-2][i]*J(t)
    show('small-mass control',i,m)
    assert abs(m-[s,d,g][i])<A('1e-7')
t=A(1)/4
m=A0(0,t,A(1))-4*A0(0,t,A(1)/4)+J(t)
coef=3*m/J(t)
xi=(1-coef/goal)/6
show('positive m², minimal p, fitted xi, shift, B, A(.25)/A(0),A(1)/A(0)',t,coef,xi,-2*(1-6*xi),m/goal,*[(A0(0,t,q)-2*xi*J(t))/(m/goal) for q in [A(1)/4,A(1)]])
assert 0<xi<A(1)/6
for count in range(3,100):
    for nd in range(count+1):
        ns=count-nd
        for nv in range(1,count//2+1):
            p=3*(ns*s+nd*d+nv*g)/(count-2*nv) if 2*nv<count else A(100)
            if abs(p-goal)<goal/100:
                show('first minimal massless mix gate S D V p',ns,nd,nv,p)
                break
        else:continue
        break
    else:continue
    break
B=8*A(2).log()/3
def num(t):return A0(0,t,A(1))-4*A0(0,t,A(1)/4)+J(t)
l=A('.0001');h=A('.002')
assert 20*num(l)>goal*B>20*num(h)
for i in range(36):
    x=(l+h)/2
    if 20*num(x)>goal*B:l=x
    elif 20*num(x)<goal*B:h=x
    else:break
assert 20*num(l)>goal*B>20*num(h)
xi=(1-3*B/(20*J(l).union(J(h))))/6
p=(A0(0,h,A(1))-2*xi*J(l))*20/B
show('joint fit t, xi, shift, A(1) ratio lower, thermal factor lower',l.union(h),xi,-2*(1-6*xi),p,(1+h)*(-h).exp())
assert 0<xi<A(1)/6 and p>0
t=l.union(h)
inv=-20*(-t).ei()/(12*A.pi())
eta=1-inv/A('137.036')
show('induced inverse alpha, missing fraction',inv,eta)
assert eta>A('.9754')
