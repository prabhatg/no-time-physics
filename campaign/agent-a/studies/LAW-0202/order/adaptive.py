from sensor import A,ctx,theta,bits,floor
from math import factorial,comb
from fractions import Fraction as Q
ctx.prec=520
theta=1-3*(1-(-A(1)/256).exp())/8
pi=A.pi()
Z=A(1208)/315
D=A(5).sqrt()-1
B=D/10
# η is an upper bound for one minus the one-shot square-root affinity.
def pair(k):
    a=A(1)/2**k
    rate=-theta.log()/(4*a)
    E=1+D+rate
    eta=8*Z*(-pi*(2*E/B).sqrt()).exp()
    assert 0<eta<1
    # Bernoulli lower bound on powers (1-eta)^N >= 1-N eta > sqrt(.19)
    b=floor(bits(1/(2*eta)))
    assert eta*2**b<A('.5')
    # Lower bound on alias signal over both first bands.
    step=pi/(8+E.sqrt())
    t0=(pi+2*step)/(2*B*E).sqrt()
    n=floor(t0/a)+1
    t=n*a
    pmax=(-E*t).exp()/2
    f=(4/pi)**8*step**7/factorial(7)
    assert 2*step<pi/4
    g=(4*pi*B*t).sqrt()
    z0=Z/(2*pi)
    delt=2*step*f/g/z0*(-E*t-(pi+2*step)**2/(4*B*t)).exp()
    lower=delt**2/(8*pmax)
    # pad by factor 2 for rounding threshold
    u=floor(bits(2*A(20).log()/lower))+1
    assert 2**u*lower/2>A(20).log()
    return b,u,n,pmax,delt,t,B*t

for k in [8,12,16,20,24,32]:
    b,u,n,c,d,t,z=pair(k)
    assert b<u
    print(k,'necessary >2^',b,'sufficient 2^',u,'time steps',n)
    if k!=20:continue
    # Check the experiment with direct sums and a rational threshold.
    vals=[]
    for r in [0,1]:
        def f(j):
            x=A(j)/2
            y=x*pi/8
            w=(y.sin()/y)**8 if j else A(1)
            return w*(-x*x*z).exp()
        # max included |k| <= 96.5. omitted tail at integer k>=97 or 97.5
        R=96
        s=sum(f(2*i+r) for i in range(-R-r,R+1))
        U=2*(-z*(R+1)**2).exp()/(1-(-z*(2*R+3)).exp())
        vals.append(c*(s+A(0,U))/Z)
    p,q=vals
    assert p-q>d
    N=2**u
    K=floor((p+q)*N/2)
    cut=A(K)/N
    assert q<cut<p
    assert N*(p-cut)**2/(2*p)>A(20).log()
    assert N*(cut-q)**2/(2*cut)>A(20).log()
    print('k=20 choose integer if count >=',K,'else half')
