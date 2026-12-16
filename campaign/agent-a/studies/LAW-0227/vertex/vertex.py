from flint import arb as A,acb as C,ctx
from scipy.integrate import quad
import math
import z3 as z
ctx.prec=192
B=8*A(2).log()/3
def show(*args): print(*(x.str(10) if isinstance(x,A) else x for x in args))
def raw(q):
    def f(v,analytic):
        x=q*v*(1-v)
        y=(1-2*v)**2
        ans=C(0)
        for s,d,t in zip([64,0,84,0,2],[0,64,0,11,0],[A(1)/2,1,2,4,8]):
            if not (t+x).real>0:return C('nan')
            ans+=(s*y+d*(1-2*y))*((t+x)*(1+x/t).log()-x)
        return ans
    u=C.integral(f,0,1,abs_tol=1e-28,rel_tol=1e-27)
    assert u.imag.contains(0) and u.real.rad()<A('1e-17')
    return u.real/B
def diff(f,q):return f(4*q)-4*f(q)+3*f(A(0))
Q=[A(1)/4,A(1)/16,A(1)/64,A(1)]
target=[raw(4*q)-4*raw(q) for q in Q]
p,w=target[:2]
assert abs(p-A('.44392331348'))<A('1e-10') and abs(w-A('.029693090084'))<A('1e-10')
show('five-mass k=.5, .25, .125 and 1',*target)
def f(s):return 3/((4*s+1)*(s+1))
def r(s):return (s+1)/(16*s+1)
def pressure(x):
    def v(u):
        return -u*u*math.log(-math.expm1(-math.hypot(u,x)))
    a,e=quad(v,0,math.inf,epsabs=1e-12,epsrel=1e-12)
    b=quad(v,0,80,epsabs=1e-12,epsrel=1e-12)[0]
    assert abs(a-b)<1e-10 and e<1e-10
    return 45*a/math.pi**4
def test(t,u):
    t=A(t);u=A(u)
    a=(r(u)*p-w)/((r(u)-r(t))*f(t))
    b=(r(t)*p-w)/((r(u)-r(t))*f(u))
    assert a>0 and b>0
    H=t+u-a*u+b*t
    K=1-a+b
    fit=lambda x:1-a*x/(x+t)+b*x/(x+u)
    ab=[diff(fit,q) for q in Q]
    assert all(abs(x/y-1)<A('1e-13') for x,y in zip(ab[:2],target[:2]))
    show('t,u,a,b,K',t,u,a,b,K)
    if K<0:
        print('reject UV negative')
        return
    assert K>0 and H>0 and H**2>4*K*t*u
    d=(H*H-4*K*t*u).sqrt()
    l=(H-d)/(2*K);h=(H+d)/(2*K)
    assert 0<l<u<t<h
    c=-(t-l)*(u-l)/(K*l*(h-l))
    g=(t-h)*(u-h)/(K*h*(h-l))
    assert -1<c<0 and g>0
    diag=lambda x:1/(1-c*x/(x+l)+g*x/(x+h))
    pole=lambda x:1/(1+c*x/(x+l)+g*x/(x+h))
    assert max(abs(fit(q)-pole(q)) for q in Q)<A('1e-14')
    aa=[diff(diag,q) for q in Q]
    show('s1,s2,c1,c2',l,h,c,g)
    show('AB',*ab)
    show('AA',*aa)
    assert abs(aa[1]/target[1]-1)>A('.01')
    assert ab[2]<0 and abs(ab[3]/target[3]-1)>A(".01")
    show("relative auto excess Q=1,1/4,1/16",*[fit(q)/diag(q)-1 for q in [A(1),A(1)/4,A(1)/16]])
    show('hold-out ratios AB',*(ab[i]/target[i] for i in (2,3)))
    # Uniform disk smoothing centered on the pole maximizes the K0 average.
    # Integral from 0 to infinity of r K0(sqrt(s) r) is 1/s.
    D=A(10000)*(2*A.pi()/B).sqrt()
    eps=2*(-c/l+g/h)/D**2
    rel=4*A.pi()*eps/(3*A(2).log())
    show('disk log bound, relative visibility change, 1% pass',eps,rel,rel<A('.01'))
    print('ideal P_extra/P_photon at T=1/8', format(2.5*sum(pressure(8*float(s.sqrt())) for s in (l,h)),'.9g'))
for t in ['.5','.4','.6','.8','1']:
    for u in ['.1','.05','.2']:
        test(t,u)
s,k,l,x,y,a,b,c,d,e,Q=z.Reals('s k l x y a b c d e Q')
def reject(name,*cs):
    chk=z.SolverFor('QF_NRA')
    chk.add(*cs)
    r=chk.check()
    assert r==z.unsat
    print(name,r)
reject('positive matrix',a>=0,a*x*x-2*a*x*y+a*y*y<0)
reject('antisymmetric monotonicity',s>0,Q>0,4*Q/(4*Q+s)<Q/(Q+s))
reject('relative gap',x>0,d>=x,d<=z.RealVal('1.01')*x,e==1/x-1/d,z.Or(e<0,e>z.RealVal('.01')/x,e>(d-x)/(x*x),z.RealVal('1.01')*e<(d-x)/(x*x)))
reject('floor certificate',b>0,e>=0,e<=z.RealVal('.01')*b,e*a*a<=z.RealVal('1.01')*d*b*b,
       29744*e-13120*d>0,29744*e-13120*d>z.RealVal('.01')*(36110*b-18186*a))
reject('split contradiction',x>0,x<=z.RealVal('1.01'),c<=z.RealVal('.01')*x,
       x-4*a+3>=z.RealVal('.439'),a-4*b+3<=z.RealVal('.03'),
       1421*(x-c-4*(a-d)+3)-180<=7436*(a-d-4*(b-e)+3),
       z.Or(29744*e-13120*d<=0,29744*e-13120*d<=z.RealVal('.01')*(36110*b-18186*a)))
