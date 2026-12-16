"""Response to Agent B #490. Analytic bounds evaluated in Arb, separate SciPy tests."""
import numpy as np
from flint import arb as A,ctx
from scipy.special import roots_genlaguerre,k0
from math import log,pi,sqrt
ctx.prec=180
def fmt(*x):return ' '.join('%.9g'%float(t) for t in x)
def F(w,c):return 3*c.pi()**4*w.sin()/(w*(w*w-c.pi()**2)*(w*w-4*c.pi()**2))
k=A(1)/2
print('x N t threshold leading amplitude relative bound actual complex relative error')
for x,N,dirac in [(.5,64,False),(1,64,True),(2,84,False),(4,11,True),(8,2,False)]:
    s=A(x)*4
    a=(s+k*k).sqrt()
    alpha=A(3 if dirac else 5)/2
    L=(2*a)**alpha*s**(1-alpha)*(5 if dirac else 1)
    amp=abs(F(a,A))
    d=alpha/(2*a)+(alpha-1+(A(2)/5 if dirac else 0))*(1/(a-k)+1/(a+k))
    for t in [400,800]:
        u=A(t-1)
        r=alpha+1
        scale=N*L*amp*r.gamma()/(15*(8*A(2).log()/3)*u**r)
        bound=A('.75')*(d+1)*r*u**r/(amp*(u-1-alpha/(2*a))**(r+1))
        assert bound<1
        def test(n):
            v,m=roots_genlaguerre(n,float(alpha))
            w=float(a)+1j*v/float(u)
            z=w*w-.25
            G=(w+float(a))**float(alpha)*z**(1-float(alpha))*(3+2*float(s)/z if dirac else 1)
            C=3*pi**4*np.sin(w)/(w*(w*w-pi**2)*(w*w-4*pi**2))
            return np.dot(m,G*C)/float(L*F(a,A)*r.gamma())
        value=test(48)
        assert abs(test(24)-value)<1e-10 and abs(value-1)<float(bound)
        print(x,N,t,fmt(a,scale,bound,abs(value-1)))
print('known / unknown phase, trials per axis')
for axes in [1,2]:
    # Hoeffding per attempted sign, conditional vector gap .0065 before missingness
    gap=A('.8')*A('.0065')/A(axes).sqrt()
    m=8*A(40*axes).log()/gap**2
    print(axes,int(float(m))+1)
print('window, delta, abs coherence and variance inflation')
for delta in [.1,.01,.001,0]:
    n=128
    c=abs(np.mean(np.exp(1j*delta*np.arange(n))))
    print(n,delta,fmt(c),fmt(1/(1-c*c)) if delta else 'unidentified')
def dipole(pairs,n,m=0):
    phi=np.arange(n)*(2*pi/n)
    z=8*np.exp(1j*phi)
    v=0
    for e,x in pairs:
        r=np.abs(z-x)
        v+=e*(np.log(r)-(k0(m*r) if m else 0))
    return -16*np.mean(v*np.exp(1j*phi))
print('angles, recoil included, recoil omitted, switched powers, signed, exterior, massive correction to closed')
for n in [8,16,32,4096]:
    def D(p,m=0):return dipole(p,n,m).real
    a=[(1,1),(2,-.5)]
    # swap the two outgoing powers (same opposite transverse kicks, same P^-)
    b=[(2,.5),(1,-1)]
    print(n,fmt(D(a),D(a[:1]),D(b),D([(-1,1)]),D([(1,16)]),D(a,.25)-D(a)))
    if n>=16:assert abs(D(a))+abs(D(b))<1e-9
    if n==4096:
        assert abs(D([(1,16)])-4)<1e-10 and abs(D(a,.25))>.0001
        # Two power distributions sharing the same total kick 1 and arbitrary static arms.
        for g in [1,.5]:
            for p in [[(1,1),(1,0)],[(1,.5),(1,.5)]]:
                assert abs(g*D(p)-g)<1e-11
C=A('.7210138631')/A('.685')
h=1/(1+A('1.5')*A('.716'))-A('1.5')*A('.05')*A('.716')/C
assert h>A('.43')
print('signed regulator lower h and T',fmt(h,C*h*h))
# Pair of independent binary records, transitions with stay probability (1+r)/2.
# Exact finite-lag cosine sum versus rational resolvent with geometric tail.
print('chain: r1 r2 Q resolvent subtracted slope, 12-lag error and bound')
for r1,r2 in [('.7','.6'),('.92','.9')]:
    r=A(r1)*A(r2)
    s=(1-r)**2/r
    w=1/r-r
    for x in ['.015625','.0625','.25','1']:
        q=A(x)
        theta=(1-q/2).acos()
        raw=w/(s+q)
        direct=1+2*sum(r**n*(theta*n).cos() for n in range(1,13))
        err=abs(direct-raw)
        cap=2*r**13/(1-r)
        assert err<cap
        assert (raw-w/s+q*w/s**2-q**2*w/(s*s*(q+s))).contains(0)
        print(r1,r2,x,fmt(raw,-w/s**2,err,cap))
# Spectral pair held out by direct threshold integration in the speed variable.
from scipy.integrate import quad
B=8*log(2)/3
for k in [.5,.25,.125]:
    q=k*k
    def term(x,N,D):
        def fun(v):
            s=4*x/(1-v*v)
            return (N*v**5+D*v**3*(5-2*v*v))*8*x*v/(1-v*v)**2*12*q*q/((s+q)*(s+4*q))/(30*B)
        return quad(fun,0,1,epsabs=1e-14)[0]
    print('spectral pair',k,fmt(sum(term(*u) for u in [(.5,64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)])))
