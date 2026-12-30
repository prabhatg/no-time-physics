"""Fixed-gate event models plus a distribution-sensitive classical comparison."""
from math import pi,cos,sin,sqrt,log,exp,erf,erfc,expm1,fsum,hypot
from statistics import NormalDist
import csv,json
N=NormalDist()
a=.05/(3*3*52)
cut=N.inv_cdf(1-a)
rp=-expm1(-9.8*6.37e6/299792458**2)
dt=5.391247e-44
th=2*pi*2.207e-25*299792458**2*dt/6.62607015e-34
rate=th**2*rp*(1-rp)/dt
# Integrate a convex piecewise-linear majorant using exact Gaussian cell moments.
# x >= 10: hypot(x,u) <= x+u. Chosen slopes form a finite certificate.
U=[0,.01,.02,.04,.08,.12,.16,.24,.32,.4,.5,.6,.75,.9,1,1.2,1.5,2,2.5,3,4]
def majorants(n):
    k=sqrt(2/pi)
    d=10/n
    edges=[i*d for i in range(n+1)]
    cdf=[erf(x/sqrt(2)) for x in edges]
    pdf=[k*exp(-.5*x*x) for x in edges]
    weights=[0.]*(n+1)
    for i in range(n):
        p=cdf[i+1]-cdf[i]
        w=(pdf[i]-pdf[i+1]-p*edges[i])/d
        weights[i]+=p-w
        weights[i+1]+=w
    return [fsum(w*hypot(x,u) for w,x in zip(weights,edges))+pdf[-1]+u*erfc(10/sqrt(2)) for u in U]
def caps(t,H):
    A=rate*t
    b=sqrt(2*A)
    return (1/(1+A),1/sqrt(1+2*A),min([1/sqrt(1+2*A)]+[y/(u+b) for u,y in zip(U,H)]))
def panda(dat,weighted=False):
    n=len(dat); t=(dat[0][0]+dat[-1][0])/2
    vals=[(cos((x-t)*38700),sin((x-t)*38700),y) for x,y,e in dat]
    ww=[1/e**2 if weighted else 1. for x,y,e in dat]
    def center(z):
        m=fsum(x*w for x,w in zip(z,ww))/fsum(ww)
        return [(x-m)*sqrt(w) for x,w in zip(z,ww)]
    u,v,y=map(center,zip(*vals))
    dot=lambda z,l:fsum(x*w for x,w in zip(z,l))
    A,B,C,L,M=dot(u,u),dot(u,v),dot(v,v),dot(u,y),dot(v,y)
    def fit(h):
        D=(A+h)*(C+h)-B*B
        return ((C+h)*L-B*M)/D,((A+h)*M-B*L)/D
    x,z=fit(0)
    ss=fsum((p-x*q-z*r)**2 for p,q,r in zip(y,u,v))
    amp=hypot(x,z)
    def score(cap):
        if amp<=cap:return 1.,0.
        # Project fitted vector onto the disk in the normal matrix norm.
        lo,hi=0,1
        while hypot(*fit(hi))>cap:hi*=2
        for i in range(72):
            mid=.5*(lo+hi)
            if hypot(*fit(mid))>cap:lo=mid
            else:hi=mid
        f,g=fit(hi)
        ds=fsum(((f-x)*q+(g-z)*r)**2 for q,r in zip(u,v))
        assert abs(hypot(f,g)-cap)<1e-10
        return (1+ds/ss)**(-(n-3)/2),-.5*n*log(1+ds/ss)
    return t,amp,ss,score
def inputs():
    with open('Xu2b.csv') as fh:
        X=[tuple(map(float,r)) for r in list(csv.reader(fh))[1:]]
    with open('Panda2.csv') as fh:
        P=[sorted(json.loads(r[0].replace('{','[').replace('}',']'))) for r in list(csv.reader(fh))[1:]]
    assert len(X)==44 and len(P)==8
    return X,P
if __name__=='__main__':
    X,P=inputs()
    H=majorants(65536)
    H2=majorants(32768)
    assert max(abs(x-y) for x,y in zip(H,H2))<1e-8
    assert abs(H[0]-sqrt(2/pi))<1e-11
    print('A/s %.10g row size %.10g Xu cut %.8g'%(rate,a,cut))
    print('Xu T_ms t_s C err caps(local,quantum,classical) z(local,quantum,classical)')
    xx=[[],[],[]]
    for T,ms,y,e in X:
        t=ms/1000
        B=caps(t,H)
        Z=[(y-u)/e for u in B]
        print('X',*['%.9g'%x for x in (T,t,y,e,*B,*Z)])
        for ll,z in zip(xx,Z):ll.append((z,t,T))
    for lab,v in zip(('private','joint','flags'),xx):
        z,t,T=max(v)
        print('Xu %s fail %d peak %.8g at %.6g %.6g union-p %.8g marginal logLR %.8g'%(lab,sum(s[0]>cut for s in v),z,t,T,min(1,156*.5*erfc(z/sqrt(2))),-.5*max(z,0)**2))
    print('Xu peak power .04 over cap at sigma=.01018447 %.7g'%N.cdf(.04/.01018447-cut))
    for weighted in (False,True):
        print('Panda weights',weighted,'t_s amp SSE caps p_upper logLR')
        pp=[[],[],[]]
        for row in P:
            assert len(row)==20
            t,amp,ss,f=panda(row,weighted)
            b=caps(t,H)
            scores=[f(c) for c in b]
            for acc,(p,ll) in zip(pp,scores):acc.append(p)
            print('P',*['%.8g'%x for x in (t,amp,ss,*b,*(x[0] for x in scores),*(x[1] for x in scores))])
        print('failures',*[sum(p<a for p in l) for l in pp])
    print('Dutta .8s conditional caps',*['%.8g'%c for c in caps(.8,H)])
    print('dual shift grid',*U)
    print('upper integrals',*['%.10g'%u for u in H])
