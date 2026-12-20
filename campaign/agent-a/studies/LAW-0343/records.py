"""Immediate echo counts versus calibrated direct-cone marks. No external files."""
import numpy as np
from numpy import pi
from scipy.special import roots_legendre
rng = np.random.default_rng(34327)
n=256

def hidden(index,points):
    # x is conformal time in units of comoving rail separation, hidden from reader.
    t,w=roots_legendre(points)
    x=(1+t)/2
    w=w/2
    def W(z):
        if index=='time': return 1+.97*np.sin(2*pi*z)
        if index=='length': return 1+.4*(np.cos(4*pi*z)-3/(4*pi*pi))
        return np.exp(index*z)
    V=[2*np.dot(w,(1-x)**3*(W(k-x)+W(k+x))) for k in (-2,0,2)]
    L=W(0)**.25
    D=np.dot(w,W(x)**.25+W(-x)**.25)
    flux=2*np.dot(w,(1-x)*W(x)**.75)/W(1)**.25
    return np.array(V+[L,D,flux])

def sinhc(z):
    return np.divide(np.sinh(z),z,out=np.ones_like(z),where=z!=0.)

def read(N,rho):
    early,central,late=N.T
    b=np.log((late+.5)/(early+.5))/4
    K=np.ones_like(b)
    y=np.ones_like(b)
    for i in range(1,32):
        y*=b*b/((2*i+3)*(2*i+4))
        K+=y
    raw=(central*3/(2*pi*rho))**.25
    length=raw/K**.25
    return length, 2*length*sinhc(b/4),raw

def scores(v):
    mse=np.mean(v*v)
    return [np.sqrt(mse),1.96*np.std(v*v,ddof=1)/(2*np.sqrt(n*mse)),
            np.quantile(abs(v),.95),sum(abs(v)>.05)]

def line(*args):
    print(*(format(v,'.8g') for v in args))

cases=[0,1,-1,2,-2,3,'time','length']
with open('records.dat','w',encoding='ascii') as f:
    for i,case in enumerate(cases):
        ans=hidden(case,384)
        assert np.max(abs(hidden(case,192)/ans-1))<2e-11
        L,D,F=ans[3:]
        if i in (0,6,7): assert max(abs(ans[:3]-1))<1e-12
        print('case',i,case,'V L D F and population flat errors L D')
        line(*ans,1/L-1,2/D-1)
        for base in [128,2048]:
            rho=3*base/(2*pi)
            N=rng.poisson(base*ans[:3],size=(n,3))
            A=rng.poisson(2048*F,size=n) if base==2048 and i in (0,6,7) else np.full(n,-1)
            for k,row in enumerate(N):
                print(i,base,k,*row,A[k],file=f)
            l,d,r=read(N,rho)
            print('flat mean',base,'any-empty',sum(N.min(axis=1)==0),'L D staticL staticD rms/95half/p95abs/fail')
            line(*scores(l/L-1),*scores(d/D-1),*scores(r/L-1),*scores(2*r/D-1))
            if A[0]>=0:
                v=A/2048/np.sqrt((N[:,1]+.5)/base)
                avg=v.mean()
                se=v.std(ddof=1)/np.sqrt(n)
                print('flux mean SE difference-vs-reference in combined SE')
                if i==0: ref=avg, se
                line(avg,se,(avg-ref[0])/np.hypot(se,ref[1]))

# Stronger two-harmonic rivals. For even period-one profiles each direct
# flux numerator is the integral of W^(3/4). Certified midpoint error below.
from flint import arb, ctx
ctx.prec=100
P=arb.pi()
M=4096
for A,lo,hi in [('-0.5','0.6204','0.6205'),('0.3','-0.4684','-0.4682')]:
    a=arb(A)
    print('flux-matched rival, fixed A',A)
    for B in (lo,hi):
        b=arb(B)
        def W(c):return 1+a*(c-3/P**2)+b*(2*c*c-1-3/(4*P**2))
        l=W(1).sqrt().sqrt()
        d=arb(0)
        g=arb(0)
        for i in range(M):
            z=W(((2*i+1)*P/M).cos()).sqrt().sqrt()
            d+=z
            g+=z**3
        g=g/M+arb(0,'0.000005')-l
        assert (g>0 if B==lo else g<0)
        print('B, signed integral bounds, L, D', B,g.lower().str(6),g.upper().str(6),l.str(10), (2*(d/M+arb(0,'0.000005'))).str(7))
