"""Classical ensemble forecast. Use normalized distances, integrate B analytically."""
import sys
sys.path.insert(0,'../external')
from pathlib import Path
import constraints as ext
from scipy.special import log_ndtr, roots_legendre,logsumexp
from scipy.stats import beta
from flint import arb as A,ctx
import numpy as np
ctx.prec=160
R=1/3400
z,m,dm,h,dh,r=np.loadtxt('../sky/pairs.dat').T
y=np.stack([m,h],axis=1)
W=np.array([np.linalg.inv([[x*x,p*x*t],[p*x*t,t*t]]) for x,t,p in zip(dm,dh,r)])
def show(tag,*args):print(tag,*['%.7g'%x if isinstance(x,float) else x for x in args])
def reference(o):
    a=o[:,None]
    def E(z):return np.sqrt(1+a*((1+z)**3-1+R*((1+z)**4-1)))
    def dist(z,n):
        g,w=roots_legendre(n);x=np.log1p(z)
        v=np.exp(x*(1+g)/2)
        return (v/E(v-1))@w*x/2
    p=np.zeros((len(o),36))
    p[:,7:19:2]=np.column_stack([dist(j,32) for j in z])
    p[:,8:19:2]=1/E(z)
    p[:,19:25]=E(ext.z);p[:,25]=dist(ext.zstar,80)
    return p
def loss(p,k,mode,lo,hi,verify=False):
    t=p[:,7:19].reshape(-1,6,2)[:,:k];i=W[:k];d=y[:k]
    aa=np.einsum('nji,jik,njk->n',t,i,t)
    ab=np.einsum('nji,jik,jk->n',t,i,d)
    D=np.sqrt(np.einsum('ji,jik,jk',d,i,d))
    cap=np.sqrt(2*np.pi)*hi/((hi-lo)*(D-10))
    if mode==2:
        b0,sd=ext.cmb_distance(p[:,25])
        aa+=1/sd**2;ab+=b0/sd**2
        cap=min(cap,np.sqrt(2*np.pi)*2*hi*ext.error/ext.theta/(hi-lo))
    b=ab/aa;v=d-b[:,None,None]*t
    x=np.einsum('nji,jik,njk->n',v,i,v)
    if mode>0:x-=2*ext.sn(p[:,19:25])
    if mode==2:x+=((b-b0)/sd)**2
    u=(lo-b)*np.sqrt(aa);v=(hi-b)*np.sqrt(aa)
    L=np.where(u>0,-v,u);U=np.where(u>0,-u,v)
    p0=log_ndtr(U)
    with np.errstate(divide='ignore'):
        l=p0+np.log(-np.expm1(log_ndtr(L)-p0))+.5*np.log(2*np.pi/aa)-np.log(hi-lo)-x/2
    assert np.max(l)<np.log(cap)
    if verify:
        j=np.argmax(l)
        o=A(float(aa[j]));g=A(float(b[j]));q=A(float(x[j]))
        t=(o/2).sqrt()
        cond=(-q/2).exp()*A.pi().sqrt()/(2*t*(hi-lo))*(((hi-g)*t).erf()-((lo-g)*t).erf())
        assert abs(float(cond.log())-l[j])<1.e-6
        print('Arb peak integral',cond.log().str(10))
    return l,cap
def freq(k,n):
    return '%d/%d=%.6g[%.4g,%.4g]'%(k,n,k/n,beta.ppf(.025,k,n-k+1) if k else 0,beta.ppf(.975,k+1,n-k) if k<n else 1)
def stats(p,seed):
    v=p[p[:,1]>0];n=len(p)
    print('seed, survive',seed,freq(len(v),n))
    print('launch abs>10%, reach near zstar, there abs>10%',sum(abs(p[:,2])>.1),sum(p[:,1]>-np.log(1090.95)),sum(abs(p[:,3])>.1))
    if len(v)==0:return v
    target=(v[:,4]>=.65)&(v[:,4]<=.75)
    print('target all',freq(sum(target),n),'live',freq(sum(target),len(v)))
    for j in [5,6]:
        plus=v[:,j]<0
        print('accel all',freq(sum(plus),n),'live',freq(sum(plus),len(v)),'joint target',sum(target&plus))
    show('omega live quantiles .05 .16 .5 .84 .95',*np.quantile(v[:,4],[.05,.16,.5,.84,.95]))
    if seed in (275,276,282,1275):
        for j,t in enumerate((0,.5,1.,2.,5.)):
            L=v[:,26+j*2];w=v[:,27+j*2]
            show('z positive_fraction crossing_fraction w16 w50 w84',t,(L>0).mean(),(1+.3*(w+1)<0).mean(),*np.quantile(w,[.16,.5,.84]))
    return v
def score():
    d=Path(sys.argv[1])
    sets={}
    for j in range(275,286):
        p=np.fromfile(d/('%d.bin'%j)).reshape(-1,36)
        v=stats(p,j)
        if j==280:
            t=reference(np.array([1/(1+R)]))
            assert abs(v[:,4:5]).max()==0 and np.max(abs(v[:,7:26]/t[:,7:26]-1))<.0001
        if j<280:sets[j]=len(p),v
    for a,b,lo,hi in [(.15,.5,20,40),(.1,.6,15,45)]:
        print('prior',a,b,lo,hi)
        rows=[(5,0),(6,0),(6,1),(6,2)]
        for order in (300,600):
            u,w=roots_legendre(order);ref=reference(a+(u+1)*(b-a)/2)
            scores=[]
            for k,mode in rows:
                l,cap=loss(ref,k,mode,lo,hi,order==600)
                scores.append(logsumexp(l,b=w/2))
            show('U logZ train all +SN +SN+CMB',*scores)
            if order==300:old=np.array(scores)
            else:assert max(abs(old-scores))<1e-5
        for j,(n,p) in sets.items():
            logs=[]
            for (k,mode),u in zip(rows,scores):
                l,cap=loss(p,k,mode,lo,hi,j==275)
                t=logsumexp(l)-np.log(n);ess=1/np.sum(np.exp(l-logsumexp(l))**2)
                upper=(8*np.exp(t)/cap+np.log(20.)/n)/(1-np.exp(-8))
                show('seed k mode logZ logratio neff logRatioUpper95 maxID',j,k,mode,t,t-u,ess,np.log(cap*upper)-u,np.argmax(l))
                logs.append(t-u)
            show('logPredRatio',j,logs[1]-logs[0])
if __name__=='__main__':score()
