"""Two timing probes, three-category distance and fixed-density adversary."""
from fractions import Fraction as Q
from math import exp, log, sinh, cosh, sqrt
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from scipy.integrate import quad

def read(N,counts):
    # Reader has access only to N=rho*pi/24, tag order, counts X,Y,Z,U,V.
    X,Y,Z,U,V=counts
    first=((X+Z)/N)**.25
    split=(U/N)**.25+(V/N)**.25
    A=(X+Z+1.)/N
    B=(Y+Z+1.)/N
    a=A**.25;b=B**.25
    q=(Z+.5)/(N*sqrt(A*B))
    e=(a-b)**2/(2*a*b)
    lo=0.;hi=min(a/b,b/a)
    for _ in range(60):
        z=(lo+hi)/2
        guess=z*z*((3-z)/(1+z)-4*z*e/((1-z)*(1+z)))
        if guess<q:lo=z
        else:hi=z
    z=(lo+hi)/2
    assert z>0 and z<=min(a/b,b/a)
    d=sqrt(max(0,a*b*(1-z)**2/z-(a-b)**2))
    return np.array([first,split,d])

def sample(rng,scale,N):
    # In each emitter's rest chart C is the origin and emission is at -scale.
    # Fraction of time from nearest tip has density proportional to its cube.
    n=rng.poisson(N*scale**4)
    f=rng.random((4,n))
    t=scale*.5*np.sqrt(np.sqrt(f[0]))
    r=t*np.cbrt(f[1])
    x=r*(2*f[2]-1)
    perp2=np.maximum(r*r-x*x,0.)
    T=np.where(f[3]<.5,-t,t-scale)
    # Only the axial projection and squared transverse radius enter any comparison.
    return T,x,perp2

def generate(rng,N,a,b,eta):
    # Two independent samples. The second one supplies only B \ A.
    t,x,p=sample(rng,a,N)
    Z=np.count_nonzero(t+b*cosh(eta)>np.sqrt((x-b*sinh(eta))**2+p))
    r=np.sqrt(x*x+p)
    U=np.count_nonzero(-a/2-t>r)
    V=np.count_nonzero(t+a/2>r)
    s,y,q=sample(rng,b,N)
    # The A emitter in the B rest frame has negative x.
    Y=np.count_nonzero(s+a*cosh(eta)<=np.sqrt((y+a*sinh(eta))**2+q))
    return len(t)-Z,Y,Z,U,V

def report(i,N,raw,a,b,eta):
    reference=np.array([a,a,sqrt(2*a*b*cosh(eta)-a*a-b*b)])
    z=exp(-eta)
    frac=z*z*(3+z*z-4*z*cosh(log(a/b)))/(1-z*z)
    target=N*a*a*b*b*frac
    y=raw[:,2]
    zscore=(y.mean()-target)/sqrt(target/len(y))
    print('case N',i,N,'true d %.9g shared predicted observed z-score pass %.9g %.9g %.7g'%(reference[2],target,y.mean(),zscore),abs(zscore)<5)
    print('empty X Y Z U V',*np.sum(raw==0,axis=0))
    scores=np.array([read(N,row) for row in raw])
    assert np.isfinite(scores).all()
    assert np.allclose(scores/2,[read(16*N,row) for row in raw],rtol=1e-10,atol=1e-12)
    for name,data in zip(['AC','split','d'],(scores/reference-1).T):
        r=sqrt(np.mean(data**2))
        half=1.96*np.std(data**2,ddof=1)/(2*r*sqrt(len(data)))
        print(name,'bias rms half q025 q975 miss05 pass',*['%.7g'%v for v in [data.mean(),r,half,*np.quantile(data,[.025,.975])]],sum(abs(data)>.05),r<.05)

def twin():
    T=cosh(.5);d=2*sinh(.5);cut=1/8
    assert cut<min(d/2,T/4-d/8)
    coeff=np.convolve([1,-4,6,-4,1],[1,4,-15])
    assert sum(Q(int(c),j+3) for j,c in enumerate(coeff))==0
    def F(u):return (1-u)**4*(1+4*u-15*u*u)
    minimum=1+8*F(Q(5,9))
    assert minimum>0
    def Om(u):return (1+8*F(u))**.25
    for n,layers in [(n,k) for k in [1,2] for n in [64,128,256]]:
        z,w=roots_legendre(n)
        O=Om((z+1)/2)
        integ=lambda fun:layers*cut/2*sum(fun(O)*w)+(T-layers*cut)*fun(1.)
        shift=lambda p:integ(lambda t:p/np.sqrt(t*t+p*p))
        p=brentq(lambda p:shift(p)-d/2,0,10,xtol=1e-14)
        duration=integ(lambda t:t*t/np.sqrt(t*t+p*p))
        detector=(T-layers*cut+layers*cut/2*np.dot(w,O))/T
        print('twin layers quadrature',layers,n,'factor min p duration prescribed path length ratio',*['%.11g'%s for s in [float(minimum),p,duration,detector,Om(0)]])
        assert abs(Om(0)-1)>.1
    # Additional early internal tag at A's spatial coordinate at t=cut/2.
    def R(u):return min(u,.5-u)**3
    volume=lambda w:quad(lambda u:w(u)*R(u),0,.5,points=[.25],epsabs=1e-15)[0]
    def power(j):
        h=Q(1,4);b=Q(1,2)
        return (h**(j+4)/(j+4)+sum(c*(b**(j+k+1)-h**(j+k+1))/(j+k+1)
                for k,c in enumerate([b**3,-3*b*b,3*b,-1])))
    ratio=1+8*sum(power(j)*int(c) for j,c in enumerate(coeff))/power(0)
    assert abs(float(ratio)-volume(lambda u:1+8*F(u))/volume(lambda u:1))<1e-12
    mean=4096*(cut/2)**4
    print('additional tag subdiamond t=cut/2 volume ratio',ratio,'two means',mean,
          float(ratio)*mean,'384-shot equal-prior error upper %.9g'%(.5*exp(-384*mean*(sqrt(ratio)-1)**2/2)))

def main():
    rng=np.random.default_rng(34143)
    print('Jeffreys empty X Y Z U V, N=256',*['%.7g'%u for u in read(256,(0,0,0,0,0))])
    with open('records.dat','w') as out:
        for i,(a,b,eta) in enumerate([(1,1,1),(1,2/3,1.2),(1,2/3,.43),(1,1,4.3)]):
            for N in (256,4096):
                raw=np.array([generate(rng,N,a,b,eta) for _ in range(384)])
                for j,v in enumerate(raw):print(i,N,j,*v,file=out)
                report(i,N,raw,a,b,eta)
    twin()
if __name__=='__main__':main()
