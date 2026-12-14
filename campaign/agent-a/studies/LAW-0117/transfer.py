"""Independent leading-order estimator. No call to the time-stepped device."""
import numpy as np
from scipy.special import roots_legendre
from readers import rows,table,defaultdict,digest,sign
from functools import lru_cache

def sine_terms(p,q):
    # Returns frequency, integrated signed stress-rate coefficient, and bond endpoints.
    w2,V=np.linalg.eigh([[1.,-.5],[-.5,.5]])
    for s,h in ((1,p),(-1,q)):
        for j,w in enumerate(np.sqrt(w2)):
            vi,vt=V[:,j]*(.001*V[0,j]/w)
            yield w,-.25*vi,0,s*.5
            yield w,-.25*(vt-vi),s*.5,s
        yield h,-.01*.25*h**3,0,s*.25
        yield h,.01*.75*h**3,0,s*.75

@lru_cache(None)
def flux(p,q,n=32,distributed=False):
    w,A,x,y=np.array(list(sine_terms(p,q))).T
    m,b=roots_legendre(n)
    if not distributed:
        # Integrate products of two delayed sines from the later front to the cut.
        d=1-m[:,None]*(x+y)/2
        start=np.maximum(d[:,:,None],d[:,None,:])
        half=(48-start)/2
        center=48-half
        phase=w*(center-d[:,None,:])
        result=0.
        for z in (-1,1):
            val=half*np.cos(phase+z*phase.transpose(0,2,1))*np.sinc(half*(w+z*w[:,None])/np.pi)
            result-=z*((val@A)@A)
    else:
        # Spread each bond uniformly. Integrate sin over contributing delays analytically.
        result=[]
        a,b0=roots_legendre(10)
        g,b1=roots_legendre(3*n)
        for u in m:
            lo=1-np.maximum(u*x,u*y)
            hi=1-np.minimum(u*x,u*y)
            ends=np.unique(np.r_[0.,lo,hi,2.])
            width=np.diff(ends)/2
            t=np.r_[(ends[:-1,None]+width[:,None]*(1+a)).ravel(),25+23*g]
            wt=np.r_[(width[:,None]*b0).ravel(),23*b1]
            span=np.clip(t[:,None]-lo,0,hi-lo)
            v=span/(hi-lo)*np.sinc(w*span/(2*np.pi))*np.sin(w*(t[:,None]-lo-span/2))
            result.append(wt@((v@A)**2))
    return .5e-6*(b*m*(1-m*m)**2)@result

def estimate(rec,side):
    row=next(r for r in rec if r[0]==side*2)
    a,b=row[2]/40000,row[4]/40000
    t=.5*(a+b)
    y=1-(.5*(b-a)-.25)/.01
    assert -1<=y<=1 and .95*t<np.pi
    return np.arccos(y)/t

def main():
    log=defaultdict(list)
    for r in rows('extra'):log[r['case']].append(tuple(int(v) for k,v in r.items() if k not in ('case','row')))
    a={(r['case'],int(r['n'])):r for r in rows('survey')}
    out=[]
    for key,rec in log.items():
        assert digest(rec)==a[key,16]['hash']
        f,g=estimate(rec,1),estimate(rec,-1)
        y=flux(f,g)
        p,q=int(key[1:3])*.01,int(key[3:5])*.01
        truth=float(a[key,16]['px'])
        change=abs(float(a[key,8]['px'])-truth)
        valid=abs(truth)>max(1e-13,5*change,5*float(a[key,16]['errorP']))
        out.append([key,f,g,p,q,y,truth,change,int(valid),int(sign(y)==sign(truth)),
                    flux(p,q),flux(p,q,64),flux(p,q,32,True),flux(p,q,64,True),
                    digest([r for r in rec if r[0]!=-2]),digest([r for r in rec if r[0]!=2])])
    table('predictions','case inferredR inferredL trueR trueL predicted measured change eligible correct ideal refined spread spreadFine onlyR onlyL',out)
    print('frequency error',max(abs(r[j]-r[j+2]) for r in out for j in [1,2]))
    print('eligible, correct, total',sum(r[8] for r in out),sum(r[8]*r[9] for r in out),sum(r[9] for r in out))
    print('max errors predictor and ideal',*(max(abs(r[k]-r[6]) for r in out) for k in (5,11)))
    print('quadrature',*(max(abs(r[k]-r[k+1]) for r in out) for k in (10,12)))
    print('distributed reversals',sum(r[11]*r[13]<0 for r in out))
    for j in (14,15):
        hits=[(r[0],s[0]) for r in out for s in out if r[j]==s[j] and r[6]>0>s[6] and r[8]*s[8]]
        print('one extra digest collisions',j,len(hits),hits[:3])
if __name__=='__main__':main()
