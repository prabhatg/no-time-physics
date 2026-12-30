"""Check the fourth difference and moving dispersion. No fitted data."""
from math import sin,cos,tan,sqrt,atan2
from cmath import exp
from itertools import product
from fractions import Fraction as F
# Direct accumulation over 8 equal thirds; one start lag of 2 thirds.
def segments(E,p,q):
    return [sum(E(p+q*(a*x+b*y)) for x,y in zip([1]*3+[-1]*3+[0]*2,[0]*2+[1]*3+[-1]*3)) for a,b in product(range(2),repeat=2)]
def notch(E,p,q):
    a,b,c,d=segments(E,p,q)
    return d-c-b+a
n=0
for p,q,j in product(range(-8,9),range(1,9),range(9)):
    E=lambda x:x**j
    m=notch(E,p,q)
    s=lambda u:E(p+u)+E(p-u)-2*E(p)
    assert m==s(2*q)-4*s(q)
    if j<4: assert not m
    if j==4: assert m==24*q**4
    n+=1
print(n,'exact offset histories across powers 0 to 8')
def W(u,k):
    return atan2(sqrt(sin(u)**2+(cos(u)*sin(k))**2),cos(u)*cos(k))
def derivative(fun,x,h):
    return (fun(x-2*h)-8*fun(x-h)+8*fun(x+h)-fun(x+2*h))/(12*h)
def second(fun,x,h):
    return (-fun(x+2*h)+16*fun(x+h)-30*fun(x)+16*fun(x-h)-fun(x-2*h))/(12*h*h)
err=[0]*5
n=0
for u,k in product((.35,.6,.9,1.2),(-.8,-.24,0,.4,1.1)):
    w=W(u,k)
    z=exp(-1j*w)
    # characteristic polynomial of streaming times coin
    assert abs((z-exp(-1j*k)*cos(u))*(z-exp(1j*k)*cos(u))+sin(u)**2)<2e-14
    v=cos(u)*sin(k)/sin(w)
    H=sin(u)*cos(k)/sin(w)
    assert abs(H*H+v*v/cos(u)**2-1)<1e-13
    fn=lambda a:W(u,a)
    exact=H*(1-v*v)
    vals=[tan(u)*second(fn,k,dx) for dx in (.004,.002,.001)]
    a,b,c=vals
    fine=(16*c-b)/15
    coarse=(16*b-a)/15
    for i,e in enumerate((derivative(fn,k,.0003)-v,derivative(lambda t:W(t,k),u,.0003)-H,fine-exact,fine-coarse,notch(fn,k,.17)-(fn(k+.34)+fn(k-.34)-4*fn(k+.17)-4*fn(k-.17)+6*fn(k)))):
        err[i]=max(err[i],abs(e))
    n+=1
assert max(err)<1e-8
print(n,'band checks. Velocity, gap, curvature, refinement, notch errors below 1e-8')
# Notch transfer at finite recoil k. Same inertial mass in the continuous rival.
for u in (.35,.9):
    for name,E in [('walk',lambda a:W(u,a)),('SR',lambda a:sqrt(tan(u)**2+a*a))]:
        for q in (.16,.08,.04):
            D=lambda a:E(a)+E(-a)-2*E(0)
            J=(D(2*q)-4*D(q))/(3*D(q))
            print('mu %.2f %s q %.2f normalized notch %.9g divided by q^2 %.8g'%(u,name,q,J,J/q**2))
# One doubled pulse loop plus three idle loops against four ordinary loops.
# Model exact impulse operations with seven momentum amplitudes. hbar=t=q=1.
from cmath import exp
for b4,b6 in ((0,0),(.003,0),(.003,.0001)):
    E=lambda p:p*p/10+b4*p**4+b6*p**6
    def arm(p,pattern):
        z=1
        base=p
        for q in pattern:
            for kick in (q,-2*q,q):
                p+=kick
                if p!=base or q==0:
                    if q!=0:z*=exp(-1j*E(p))
            if q==0:z*=exp(-2j*E(p))
            assert p==base
        return z
    vv=[]
    for p in range(-3,4):
        v=arm(p,(2,0,0,0))*arm(p,(1,1,1,1)).conjugate()
        assert abs(v-exp(-1j*notch(E,p,1)))<1e-12
        if not b6:assert abs(v-exp(-24j*b4))<1e-12
        vv.append(v)
    C=sum(vv)/len(vv)
    print('coherent four-loop b4 %.6g b6 %.6g C %.9g %+.9gi modulus %.10g'%(b4,b6,C.real,0 if abs(C.imag)<1e-14 else C.imag,abs(C)))
    assert (abs(C)<.99999)==bool(b6)
# Mixed sign average identity at each active time bin, even for independent kicks.
m=0
for p,i,j,k in product(range(-6,7),(1,2),(1,2),range(9)):
    E=lambda p:p**k
    S=lambda f,p,q:f(p+q)+f(p-q)-2*f(p)
    out=sum(E(p+a*i+b*j)-E(p+a*i)-E(p+b*j)+E(p) for a,b in product((-1,1),repeat=2))
    assert out==S(lambda x:S(E,x,i),p,j)
    m+=1
print('exact sign sums',m)
