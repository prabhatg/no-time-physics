"""Joint Poisson increments and independent pulse. The reader receives counts only."""
import numpy as np
from scipy.special import beta
from scipy.optimize import brentq
from scipy.stats import binomtest,t
from scipy.integrate import quad
from math import sqrt,pi,prod,comb,log,exp
from numpy.polynomial import Polynomial as P
def prob(d):return prod((d-j)/(2*d-j) for j in range(4))
def impulse(p):
    coeff=[]
    for j in range(0,4*p+1,2):
        def f(u):
            return 96*comb(4*p,j)*(1+u)**(4*p-j)*min(u,1-u)**(j+3)/((j+1)*(j+3))
        coeff.append(quad(f,0,1,points=[.5])[0])
    return P(coeff)(P([1,-9/sqrt(pi*32000/24)]))
def profile(d,r):
    return sqrt(quad(lambda u:6*u*(1-u)*(1+u*(r-1))**(d-4),0,1)[0])
def read(pairs,rel,n,q,quiet,shots):
    if not pairs or not n or not 0<rel/pairs<.125:return [np.nan]*3
    d=brentq(lambda u:2*prob(u)-rel/pairs,3,1e6)
    if min(np.diff(q))<=0 or q[0]/n<.12**d or q[4]/n>.85**d:
        return [d,np.nan,np.nan]
    a,b,_,h,_=(q/n)**(1/d)
    return [d,(b-a)/(h-a),4*(quiet/shots)/sqrt(pi)*profile(d,h/a)]
def host(ps):
    d=np.array([4*p+4 for p in ps])
    w=3.**(d-4)*beta(d-3,4)
    w/=sum(w)
    T=np.array([1/3,4/9,5/9,2/3,.72,1.])
    F=(T[:,None]**d)@w
    F[-1]=1.
    pc=sum(a*b*beta(i+j-3,4)/beta(i-3,4) for i,a in zip(d,w) for j,b in zip(d,w))
    W=sum(impulse(p) for p in ps)/len(ps)
    q=quad(lambda x:exp(-x*x*W(x)),0,2,epsabs=1e-14)[0]/2
    return pc,F,q
with open('trials.tsv','w') as f:
    print('host e trial pairs related n m0 m1 m2 m3 m4 shots quiet D gap Y'.replace(' ','\t'),file=f)
    for p,ps in [(1,[1]),(2,[2]),(23,[2,3])]:
        pc,F,q=host(ps)
        d0=brentq(lambda u:prob(u)-pc,3,1e6)
        r=(F[3]/F[0])**(1/d0)
        y0=4*q/sqrt(pi)*profile(d0,r)
        print('host',p,'ordered %.9f first %.10g quiet %.9f D* %.6f limit %.7f'%(pc,F[0],q,d0,y0))
        for e in [28,30]:
            N=2**e
            def Y(d,ratio):return 4*q/sqrt(pi)*profile(d,ratio**(1/d))
            # Delta-method record contributions at the true record ratios.
            delta=1e-5
            ratio=F[3]/F[0]
            ud=(Y(d0+delta,ratio)-Y(d0-delta,ratio))/(prob(d0+delta)-prob(d0-delta))
            ur=(Y(d0,ratio*exp(delta))-Y(d0,ratio*exp(-delta)))/(2*delta)
            vr=(2*pc*(1-2*pc)*ud**2+2*ur**2*(1/F[0]-1/F[3]))/N
            print('predicted record SD %.7f'%sqrt(vr))
            rows=[[],[]]
            for trial in range(32):
                g=np.random.default_rng([388,p,e,trial])
                pairs=g.poisson(N/2)//2
                rel=g.binomial(pairs,2*pc)
                v=g.poisson(np.diff(np.r_[0,F])*N/2).cumsum()
                m,n=v[:-1],v[-1]
                y=np.random.default_rng([388,p,e,trial,1]).binomial(32768,q,4)
                for j,k in enumerate([1,4]):
                    shots=32768*k
                    quiet=sum(y[:k])
                    out=read(pairs,rel,n,m,quiet,shots)
                    rows[j].append(out)
                    print(p,e,trial,pairs,rel,n,*m,shots,quiet,*['%.9g'%a for a in out],sep='\t',file=f)
            for shots,vals in zip([32768,131072],rows):
                a=np.array(vals)
                z=a[np.isfinite(a[:,2]),2];m=len(z)
                delta=t.ppf(.975,m-1)*np.std(z,ddof=1)/sqrt(m)
                h=sum(abs(z-1)<.03)
                ci=binomtest(h,32).proportion_ci()
                gap=np.median(np.where(np.isfinite(a[:,1]),abs(a[:,1]*3-1),np.inf))
                print('logN',e,'shots',shots,'valid',m,'hits',h,'[%.4f,%.4f]'%tuple(ci),
                      'mean %.6f [%.6f,%.6f]'%(z.mean(),z.mean()-delta,z.mean()+delta),
                      'q10/50/90 %.5f %.5f %.5f'%tuple(np.quantile(z,[.1,.5,.9])),
                      'gap median %.5f shot RSD %.5f'%(gap,sqrt((1-q)/(shots*q))))
for d in (8,12):
    # coeval age 0.5, d_spatial 0.8
    lens=.1**(d-1)*(.1+d*.8/4)
    print('D',d,'wide void %.9f %.9f exposure95 %.7g'%(exp(-2**27*lens),exp(-2**29*lens),-2*log(.05)/lens))
# Exploratory high-statistics cross-check. Integrate out binomial pulse noise exactly.
from scipy.special import bdtr
from numpy.polynomial.legendre import leggauss
def replicate(p,ps,e):
    pc,F,q=host(ps)
    N=2**e
    n=100000
    g=np.random.default_rng([388,388,p,e])
    pairs=g.poisson(N/2,n)//2
    rel=g.binomial(pairs,2*pc)
    v=g.poisson(np.diff(np.r_[0,F])*N/2,(n,6)).cumsum(axis=1)
    lo,hi=np.full(n,3.),np.full(n,100.)
    assert np.all((rel>0)&(rel/pairs<2*prob(100)))
    for _ in range(50):
        d=(lo+hi)/2
        low=prob(d)<rel/(2*pairs)
        lo,hi=np.where(low,d,lo),np.where(low,hi,d)
    ages=(v[:,:5]/v[:,5,None])**(1/d[:,None])
    valid=(np.diff(ages,axis=1).min(axis=1)>0)&(ages[:,0]>=.12)&(ages[:,4]<=.85)
    gaperr=np.where(valid,abs(3*(ages[:,1]-ages[:,0])/(ages[:,3]-ages[:,0])-1),np.inf)
    print("replica gap",p,e,"q10/50/90 %.7f %.7f %.7f"%tuple(np.quantile(gaperr,[.1,.5,.9])))
    ratio=ages[:,3]/np.maximum(ages[:,0],.1)
    def calc(k):
        u,w=leggauss(k)
        return 4*np.sqrt(sum(3*m*(1-t*t)/4*(1+(1+t)*(ratio-1)/2)**(d-4) for t,m in zip(u,w))/pi)
    y=calc(20)
    assert np.max(abs(y[valid]-calc(32)[valid]))<1.e-9
    for shots in [32768,131072]:
        lower=np.floor(.97*shots/y).astype(int)
        upper=np.ceil(1.03*shots/y).astype(int)-1
        vals=np.where(valid,bdtr(upper,shots,q)-bdtr(lower,shots,q),0.)
        print('integrated',p,e,shots,'valid',sum(valid),'of',n,'pass %.6f MCSE %.6f'%(vals.mean(),vals.std(ddof=1)/sqrt(n)))
for p,ps in [(2,[2]),(23,[2,3])]:
    for e in (28,30):replicate(p,ps,e)
# New, independent cross section per lens, each observer uses counts only.
for e in (28,30):
 for T in (.5,.6):
    g=np.random.default_rng([388,13,e,int(10*T)])
    N=2**e; n=100000; D=12
    pairs=g.poisson(N/2,n)//2
    rel=g.binomial(pairs,2*prob(D))
    lo,hi=np.full(n,3.),np.full(n,100.)
    for _ in range(50):
        d=(lo+hi)/2
        low=prob(d)<rel/(2*pairs)
        lo,hi=np.where(low,d,lo),np.where(low,hi,d)
    # fraction of whole tip volume
    f=T**D
    lens=(T-.4)**(D-1)*(T-.4+D*.8/4)
    c,a,b,r=g.poisson(np.array([lens,f-lens,f-lens,1-2*f+lens])*N/2,(n,4)).T
    total=c+a+b+r
    age=((c+(a+b)/2)/total)**(1/d)
    lo,hi=np.zeros(n),2*age
    for _ in range(50):
        x=(lo+hi)/2
        high=(age-x/2)**(d-1)*(age-x/2+d*x/4)<c/total
        lo,hi=np.where(high,lo,x),np.where(high,x,hi)
    valid=c>0
    err=x[valid]/.8-1
    print('ruler',e,T,'mean %.7g void %.9g'%(N*lens/2,exp(-N*lens/2)),
          'visible',sum(valid),'err q10/50/90 %.6f %.6f %.6f'%tuple(np.quantile(err,[.1,.5,.9])),
          'hits of 100000',sum(abs(err)<.03))
