"""Intervals in a 3+1 dimensional constant positive curvature patch."""
from flint import arb as R, ctx
import z3 as z
import sympy as sy
ctx.prec=224
V=4*R.pi()/3
def phi(x):
    return 2*(x/2).cosh().log()-(x/2).tanh()**2
def inv(n):
    lo,hi=R(0),R(16)
    assert n>0 and phi(hi)>n
    for _ in range(80):
        m=(lo+hi)/2
        if phi(m)>n:hi=m
        elif phi(m)<n:lo=m
        else:
            # Exact coincidences only at dyadic inputs. Check the widened bracket.
            lo,hi=m-R(2)**-77,m+R(2)**-77
            assert phi(lo)<n and phi(hi)>n
            break
    return lo.union(hi)
def bracket(a,b):
    assert a+b<1 and a.sqrt().sqrt()+b.sqrt().sqrt()>1
    def gap(t):
        return inv(a*phi(t))+inv(b*phi(t))-t
    lo,hi=R('.01'),R(16)
    assert gap(lo)>0 and gap(hi)<0
    for _ in range(44):
        mid=(lo+hi)/2
        if gap(mid)<0:hi=mid
        elif gap(mid)>0:lo=mid
        else:break
    assert gap(lo)>0 and gap(hi)<0
    return lo.union(hi)
def drange(f,n):
    return f(n.lower()).union(f(n.upper()))
def fmt(*xs):return ' '.join('%.10g'%float(x.mid()) for x in xs)
def interval(x):return fmt(x.lower(),x.upper())
A,B,T=R('.8'),R('1.2'),R('2.4')
d,rad=R('.2'),R('.4')
U=((1-rad**2).sqrt()*(T/2+d).cosh()).acosh()
W=((1-rad**2).sqrt()*(T/2-d).cosh()).acosh()
K0=rad.asin()/A
true=[A,B,A+B,T,U,W]
means=[V*phi(x) for x in true]
print('dimensionless geodesic ages',fmt(*true))
print('volume coefficients',fmt(*means))
print('true cycles and arm in OM light units',fmt(150*B/A,K0))
print('flat fourth root age ratio and triangle sum',fmt((means[1]/means[0]).sqrt().sqrt(),sum((v/means[2]).sqrt().sqrt() for v in means[:2])))
def infer(n):
    x,y,z0,z1,z2,z3=n
    alpha,beta=x/z0,y/z0
    lower=bracket(alpha.lower(),beta.lower())
    upper=bracket(alpha.upper(),beta.upper())
    total=lower.union(upper)
    c=z0/(V*drange(phi,total))
    def age(n0):return drange(inv,n0/(V*c))
    a,b,t,u,w=[age(m) for m in [x,y,z1,z2,z3]]
    # X0,X4 in the static frame about the midpoint of the vertical reference.
    cos=(u.cosh()+w.cosh())/(2*(t/2).cosh())
    sin=(u.cosh()-w.cosh())/(2*(t/2).sinh())
    R2=1-cos**2+sin**2
    assert a.contains(A) and b.contains(B) and t.contains(T)
    arm=R2.sqrt().asin()/a if R2>0 and R2<1 else None
    return total,c,a,150*b/a,arm
def score(scale):
    n=[]
    for m in means:
        eps=(3*R(1200).log()/(scale*m)).sqrt()
        assert eps<1
        n.append(m*R(1,eps))
    tot,c,a,b,arm=infer(n)
    assert c.contains(1) and b.contains(225)
    if arm is not None: assert arm.contains(K0)
    time=abs(b/225-1)<R('.01')
    space=arm is not None and abs(arm/K0-1)<R('.01')
    print('mean scale',scale,'total age',interval(tot),'c/true',interval(c),'H/Htrue',interval(a/A))
    print('K/Ktrue',interval(c*(a/A)**4),'cycles',interval(b),'arm',interval(arm) if arm is not None else 'inconclusive',time,space)
    return time,space
for j in [6,8,10,12]: score(10**j)
# A turn of the reference line defeats geodesic calibration.
a,b,t=[inv(2*phi(i)) for i in true[:3]]
ch=(t.cosh()-a.cosh()*b.cosh())/(a.sinh()*b.sinh())
assert ch>1
print('half scale rival, rapidity, predicted cycles',fmt(ch.acosh(),150*b/a))
# Check a dark-energy source can support positive curvature.
v,k=sy.symbols('v k',positive=True)
q=1+v/k
E=q*v-k*(q-1)**2/2
assert sy.simplify(E-v-v*v/(2*k))==0
assert sy.factor(sy.diff(E/sy.sqrt(q),v)).is_positive
# Matter cross test in a second, dilute, cold patch with no extra vacuum load.
r=sy.symbols('r',positive=True)
q=1+r/(4*k)
p=k*(q-1)**2/2
s=sy.cancel(sy.diff(p,r)/sy.diff(r*q-p,r))
assert sy.simplify(s-r/(16*k+7*r))==0
print('sound prediction for density K/10 and counted K/2',fmt(R(1)/167,R(1)/87))
def check(label,*clauses,want=z.unsat):
    solver=z.SolverFor('QF_NRA')
    solver.add(*clauses)
    out=solver.check()
    print(label,out)
    assert out==want
e,f,h,g,w,u,a,b,c,s,t,k,r,eta=z.Reals('e f h g w u a b c s t k r eta')
check('interval elasticity loss',g>0,w>0,h>=0,u>h*g,e*g==g+u,e<=1+h)
check('inverse age ratio',e>0,f>e,g*f==e,g>=1)
check('spatial embedding',u*u-w*w==1,a*a-b*b==1,s==c*(u*a+w*b),t==c*(u*a-w*b),
      (s+t)**2*w*w-(s-t)**2*u*u!=4*c*c*u*u*w*w)
check('independent sound calibration',s>0,(16*k+7*r)*s==r,(16*t+7*r)*s==r,k!=t)
check('thinning with sound fixed',k>0,t==2*k,eta==.5,eta*t==k,want=z.sat)
check('clock gate rival',g==2,k>0,t*g**4==k,t>0,k!=t,want=z.sat)
check('common absolute scale',g==2,k>0,t*g**4==k,h>0,w*g==h,t*h**4==k*w**4,want=z.sat)
# Exploratory cross-check by integrating the comoving cone directly.
u,d0=sy.symbols('u d0',positive=True)
mid=(1+d0)/2
raw=sy.integrate((u-d0)**3/u**4,(u,d0,mid))+sy.integrate((1-u)**3/u**4,(u,mid,1))
assert sy.simplify(raw.subs(d0,1))==0
assert sy.factor(-d0*sy.diff(raw,d0)-((1-d0)/(1+d0))**3)==0
# Retarded stress, conserved in the linear flat-background limit.
coords=sy.symbols('t x y z')
f=sy.Function('f')(*coords)
sign=[-1,1,1,1]
box=sum(sy.diff(f,x,x)*i for i,x in zip(sign,coords))
T=[[sy.diff(f,x,y)-(i*box if x==y else 0) for y in coords] for i,x in zip(sign,coords)]
assert all(sy.simplify(sum(i*sy.diff(T[j][l],x) for j,(i,x) in enumerate(zip(sign,coords))))==0 for l in range(4))
print('conformal diamond integral and flat stress divergence checked')
