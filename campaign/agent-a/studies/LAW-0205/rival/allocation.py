"""Independent rational bin primal/dual check after seeing cuts.py."""
from fractions import Fraction as R
import math
from flint import arb as A,ctx
from z3 import Reals,SolverFor,unsat,Or
ctx.prec=180
rows=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
g=R('6.367164221424')
a,b,c,h=Reals('a b c h')
# Derivatives of the sign polynomials with respect to b².
for r in (-10-a*h,-20*(4-2*b*b)-a*h*(5-4*b*b)):
    s=SolverFor('QF_NRA')
    s.add(a>0,h>0,b>=0,b<=1,r>=0)
    assert s.check()==unsat
print("Z3 monotone ratio residuals")
def bounds(a,s,d):
    def pref(b):
        # Sign of J/t−gT.
        y=b*b
        if s:return 10*(1-y)-a*g*y
        return 20*(1-y)*(3-y)-a*g*y*(5-2*y)
    lo=0;hi=10**16
    while hi-lo>1:
        j=(lo+hi)//2
        if pref(R(j,10**16))>0:lo=j
        else:hi=j
    u,v=R(lo,10**16),R(hi,10**16)
    assert pref(u)>0 and pref(v)<0 and v*v<R(1,2)
    return u,v
# Integral of b^k/(1-b²)^p, p=1 or 2, on [0,x]. Use 66 terms.
def moment(k,p,x):
    n=66
    z=x*x
    y=sum((1 if p==1 else j+1)*z**j/(2*j+k+1) for j in range(n))
    tail=z**n*((n+1)/(1-z)+z/(1-z)**2)/(2*n+k+1)
    return x**(k+1)*y,x**(k+1)*(y+tail)
def integral(a,s,d,b):
    j4=moment(4,1,b); j2=moment(2,1,b)
    t6=moment(6,2,b); t4=moment(4,2,b)
    def r(i):
        k=i if s else 1-i
        return ((s-2*d)*t6[k]+5*d*t4[i])*a/15,((s-2*d)*j4[k]+6*d*j2[i])*2/3
    return r(0),r(1)
def tick(x):return int((x*10**11).floor().unique_fmpz())
T=J=dual=R(0)
for a,s,d in rows:
    lo,hi=bounds(a,s,d)
    # Back off a small rational distance for a feasible primal solution.
    p=lo-R(1,10**14)
    (_,j),(t,_)=integral(a,s,d,p)
    (u,_),_=integral(a,s,d,lo)
    _,(_,v)=integral(a,s,d,hi)
    dual+=v-g*u; T+=t;J+=j
    print("threshold",a,"velocity lower at 1e-16",int(lo*10**16))
B=8*A(2).log()/3
def ar(x):return A(x.numerator)/x.denominator
assert ar(T)<B
lower=ar(J); upper=ar(dual)+ar(g)*B
assert lower<upper and upper-lower<A('1e-10')
soft=sum((s+4*d)*(A(a)/64).expint(1)/3 for a,s,d in rows)
print("outward 1e-11 soft induced",tick(lower),tick(upper)+1)
print("outward 1e-11 fraction",tick(lower/soft),tick(upper/soft)+1)
# Direct numerical cross-check in squared mass. No dependency on cuts.py.
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import exp1
def jt(x,a,s,d):
    v=math.sqrt(1-a/x)
    return (s*v**5+d*v**3*(5-2*v**2))/30,(s*v**3+2*d*v*(3-v**2))/(3*x)
def weight(g):
    T=J=0
    for row in rows:
        a=row[0]
        u=brentq(lambda x:jt(x,*row)[1]/jt(x,*row)[0]-g,a+1e-8,1000)
        T+=quad(lambda x:jt(x,*row)[0],a,u,epsabs=1e-13,epsrel=1e-13)[0]
        J+=quad(lambda x:jt(x,*row)[1],a,u,epsabs=1e-13,epsrel=1e-13)[0]
    return T,J
G=brentq(lambda g:weight(g)[0]-8*math.log(2)/3,1,100)
Z=sum((s+4*d)*exp1(a/64)/3 for a,s,d in rows)
assert abs(weight(G)[1]-float(lower))<1e-10
print("numerical multiplier, T, J, fraction"," ".join("%.9f"%v for v in (G,*weight(G),weight(G)[1]/Z)))
