"""Differential transfer, one-loop check, global Wilsonian rivals."""
import sympy as S
t,z,v,k,x,y=S.symbols('t z v k x y',positive=True)
F=S.Function('F')
G=S.Function('G')
def check(name,expr):
    assert S.simplify(expr.doit())==0,name
    print(name,'OK')
a,b=F(t),G(t)
def L(u):return v*u.diff(v,2)+u.diff(v)
def R(u):return z*u.diff(z,2)+2*u.diff(z)
def profile(u):return u.subs(t,z/v)/v**2
H=S.Function('H')(v,z)
check('commuting Laplacians',L(R(H))-R(L(H)))
res=t*b.diff(t)+2*b+a.diff(t)
check('scaled residual',v**3*(L(profile(b))+R(profile(a))).subs(z,v*t)-(2*res+t*res.diff(t)))
check('first integration',(t**2*b).diff(t)+t*a.diff(t)-t*res)
check('second integration',(a+2*t*b+t*t*F(t)).diff(t)-res-t*(t*F(t).diff(t)+2*F(t)+b.diff(t)))
def D(h):return t*h.diff(t)
def response(h):
    u=D(D(h+D(h)))
    return tuple(map(S.cancel,[u+D(u),-u.diff(t),(D(u)-u)/t**2]))
def verify(label,triple,C0):
    A,B,C=triple
    check(label+' transfer',2*B+t*B.diff(t)+A.diff(t))
    check(label+' hyper',2*C+t*C.diff(t)+B.diff(t))
    check(label+' ray',A+2*t*B+t*t*C-C0)
verify('arbitrary radial',response(a),0)
# Derivatives with respect to V=|W|^2 and Z=q.q before restricting to V=1.
for name,fn,test in zip('ABC',(lambda h:L(L(h)),lambda h:-L(R(h)),lambda h:R(R(h))),response(a)):
    check('ambient '+name,fn(a.subs(t,z/v)).subs({v:1,z:t})-test)
check('log anomaly',(L(L(S.log(v)**2/2))*v**2)-1)
# BP kernel H(-k t), no polynomial truncation in the derivative tests.
X=-k*t
h=S.polylog(2,X)+(1-1/X)*S.log(1-X)
for i,u in enumerate(response(h)):
    check('BP closed '+str(i),u.subs(S.polylog(1,X),-S.log(1-X))-k**i/(1+k*t)**2 if i else u.subs(S.polylog(1,X),-S.log(1-X))+1-1/(1+k*t)**2)
for m in range(1,25):
    # A_m from X^m, B_m from X^(m+1), C_m from X^(m+2)
    for i in range(3):
        n=m+i
        coeff=S.Rational((-1)**n,n*n*(n+1))
        assert S.cancel(response(coeff*t**n)[i]-(-1)**m*(m+1)*t**m)==0
print('24 nonconstant Taylor orders per channel OK')
base=(6+8/(1+2*t)**2,16/(1+2*t)**2,32/(1+2*t)**2)
verify('weak',base,14)
X=2*t
smooth=X*(2*X+9)/(X+3)**2
delta=response(smooth)
alt=tuple(S.factor(i+j) for i,j in zip(base,delta))
verify('global rival',alt,14)
def positive(name,w):
    num,den=S.cancel(w).as_numer_denom()
    for term in [num,den]:
        P=S.Poly(term,t)
        assert P.eval(0)>0 and P.count_roots(0,S.oo)==0,(name,P)
    print(name,'positive by exact root count')
A,B,C=alt
for label,u in zip(('A','B','C','AC-B^2'),(A,B,C,A*C-B**2)):
    positive(label,u)
assert [i.subs(t,0) for i in alt]==[14,12,S.Rational(32,3)]
for i,u in enumerate(delta):
    assert S.limit(u*t**(2+i),t,S.oo)==0
    print('delta',i,S.factor(u))
check('same total',S.integrate(delta[1],(t,0,S.oo)))
check('moving endpoint',S.integrate(k/(1+k*t)**2,(t,0,S.oo))-1)
# A profile which is invisible on any fixed finite set of positive nodes.
# At each node through fourth derivative vanishes; at zero h'=1.
r=t*(1-2*t)**5*(1-4*t)**5/(1+t)**15
da,db,dc=response(r)
assert all(da.subs(t,u)==0 for u in (0,S.Rational(1,2),S.Rational(1,4)))
assert db.subs(t,0)==-2
print('finite nodes match at 0,1/4,1/2, unchecked positivity, delta B0=-2')
# A counterexample if regularity of B at zero is dropped.
dA,dB,dC=response(S.log(t)/t)
check('kernel A',dA)
check('kernel B',dB-1/t**2)
# Narrow rival with lower B(0) is rejected by channel C.
da,db,dc=response(2*t/(1+k*t)**5)
assert db.subs(t,0)==-4
check('narrow C',dc.subs(t,0)+120*k)
print('C(0)=32-120k, inadmissible at k>=2')
# Second exploratory rival. Same leading tails, C(0), and real domain.
u=X/(1+X)
g=(3*u+3*u**2-2*u**3+6*u**4-4*u**5)/4
d2=response(g)
second=tuple(S.cancel(i+j) for i,j in zip(base,d2))
verify('second',second,14)
assert [w.subs(t,0) for w in second]==[14,13,32]
for i,w0 in enumerate(d2):
    assert S.limit(w0*t**(2+i),t,S.oo)==0
for label,w0 in zip(('A','B','C','AC-B^2'),(*second,second[0]*second[2]-second[1]**2)):
    positive('second '+label,w0)
# Two independent positive mixtures: smaller-origin branch and arbitrary
# close branch with a larger first moment.
eps=S.symbols('eps',positive=True)
s0=S.Rational(3,2)
s1=s0+4/eps
def atom(s):return S.Matrix([1,s,s*s])/(1+s*t)**2
small=S.Matrix([6,0,0])+8*atom(s0)
large=small+eps*(atom(s1)-atom(s0))
assert small[1].subs(t,0)==12 and large[1].subs(t,0)==16
check('hidden second moment',large[2].subs(t,0)-30-16/eps)
# Cauchy-Schwarz with an explicit two-point certificate
m,n=S.symbols('m n')
check('mixture determinant',(m+n)*(m*x*x+n*y*y)-(m*x+n*y)**2-m*n*(x-y)**2)
# Independent ray Ward test. All momenta incoming s=−t−u.
check('stress crossing',(x**2+y**2)/2-(x+y)**2/2+x*y)
