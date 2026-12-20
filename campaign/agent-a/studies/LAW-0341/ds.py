"""Flat versus de Sitter order readers. Imports the same flat control."""
from records import read as flat, sample, np, sinh, cosh, log, sqrt, exp
from math import log1p,tanh,atanh,asin
from scipy.optimize import brentq

def F(r):
    if r<.001:return r*r*(.5+r*(1/3+r*(.25+r*(.2+r/6))))
    return -log1p(-r)-r

def diamond(k,a):
    return 2*F(tanh(sqrt(k)*a)**2)/k**2

def durations(k,v):
    if v==0:return 0.,0.
    r=brentq(lambda r:F(r)-.5*k*k*v,0.,1-1.e-14,xtol=5e-15)
    return atanh(sqrt(r))/sqrt(k),sqrt(r/k)

def overlap(k,A,B,z):
    r=k*A*B*z
    T=((1-z)**2-z*(A-B)**2/(A*B))/(1-z*z)
    return 2*(F(r)+T*r*r/(1-r))/k**2

def separation(k,A,B,z):
    u=k*(A*B*(1-z)**2/z-(A-B)**2)/((1-k*A*A)*(1-k*B*B))
    if u>1:return np.nan
    return asin(sqrt(max(0.,u)))/sqrt(k)

def read(k,N,r):
    x,y,z,u,v=r
    a=durations(k,(x+z)/N)[0]
    split=durations(k,u/N)[0]+durations(k,v/N)[0]
    A=durations(k,(x+z+1)/N)[1];B=durations(k,(y+z+1)/N)[1]
    lo=0.;hi=min(A/B,B/A)
    for _ in range(55):
        p=(lo+hi)/2
        if overlap(k,A,B,p)<(z+.5)/N:lo=p
        else:hi=p
    return [a,split,separation(k,A,B,(lo+hi)/2)]

def chart(rng,k,S,N):
    # Uniform order in the flat chart, thinned by its physical volume density.
    a=1-k*S*S
    t,x,p=sample(rng,S,N/a**4)
    accept=rng.random(len(t))<(a/(1-k*(t*t-x*x-p)))**4
    return t[accept],x[accept],p[accept]

def generate(rng,k,N,A,B,P,eta):
    t,x,p=chart(rng,k,A,N)
    z=np.count_nonzero(t+B*cosh(eta)>np.sqrt((x-B*sinh(eta))**2+p))
    r=np.sqrt(x*x+p)
    u=np.count_nonzero(-P-t>r);v=np.count_nonzero(t+P>r)
    s,y,q=chart(rng,k,B,N)
    yonly=np.count_nonzero(s+A*cosh(eta)<=np.sqrt((y+A*sinh(eta))**2+q))
    return len(t)-z,yonly,z,u,v

def calibration(N,m):
    # Infer H and the duration using AC and the midpoint count only.
    X,Y,Z,U,V=m
    r=(U+V)/(2*(X+Z))
    if r<=1/16:return 0,((X+Z)/N)**.25
    # Parameter t = H*a/2.
    J=lambda t:2*log(cosh(t))-tanh(t)**2
    t=brentq(lambda t:J(t/2)/J(t)-r,1.e-3,12)
    k=sqrt(2*N*J(t)/(X+Z))
    return 2*sqrt(k),t/sqrt(k)

def main():
    rng=np.random.default_rng(341723)
    N=4096
    cases=[(.25,1,1,.8),(1.25,1,1,.8),(1.25,1,2/3,1.1),(1.5,1,1,.65),(1.5,1,1,1)]
    with open('ds.dat','w') as out:
        for i,(H,a,b,eta) in enumerate(cases):
            k=H*H/4
            A,B,P=[tanh(H*t/2)/sqrt(k) for t in [a,b,a/2]]
            z=exp(-eta)
            cosd=cosh(H*a)*cosh(H*b)-sinh(H*a)*sinh(H*b)*cosh(eta)
            d=np.arccos(cosd)/H if cosd>=-1 else np.nan
            assert np.allclose(d,separation(k,A,B,z),equal_nan=True)
            raw=np.array([generate(rng,k,N,A,B,P,eta) for _ in range(384)])
            for j,r in enumerate(raw):print(i,j,*r,file=out)
            count=np.c_[raw[:,0]+raw[:,2],raw[:,1]+raw[:,2],raw[:,2:]]
            means=N*np.array([diamond(k,a),diamond(k,b),overlap(k,A,B,z),diamond(k,a/2),diamond(k,a/2)])
            err=(count.mean(0)-means)/np.sqrt(means/len(count))
            print('case H a b eta cos(Hd) d',i,H,a,b,eta,'%.9g %.9g'%(cosd,d))
            print('predicted AC BC Z AP PC',*np.round(means,6))
            print('zscore',*np.round(err,6),'pass',max(abs(err))<5)
            hc,ac=calibration(N,raw.mean(0))
            print('pooled H a %.8g %.8g'%(hc,ac),'passH',abs(hc/H-1)<.1)
            # Exploratory split after the full-sample forecast.
            hf,af=calibration(N,raw[:192].mean(0))
            held=(np.array([read(hf**2/4,N,r) for r in raw[192:]]) if hf>0
                  else np.array([flat(N,r) for r in raw[192:]]))
            valid=np.isfinite(held[:,2])
            rtime=np.sqrt(np.mean((held[:,0]/a-1)**2))
            rd=np.sqrt(np.mean((held[valid,2]/d-1)**2)) if np.isfinite(d) and valid.any() else np.nan
            print('held-out H a time_rms distance_rms available',*np.round([hf,af,rtime,rd],8),sum(valid))
            # Means determine a hypothetical flat geometry with identical X,Y,Z.
            xa,xb,xz,_,_=means
            twin=flat(N,(xa-xz-.5,xb-xz-.5,xz-.5,0,0))[2]
            print('flat twin a b d AP mean',*np.round([(xa/N)**.25,(xb/N)**.25,twin,xa/16],8))
            for name,reader in [('flat',lambda row: flat(N,row)),('calibrated',lambda row:read(k,N,row))]:
                result=np.array([reader(row) for row in raw])
                for label,v,ref in zip(['AC','split','d'],result.T,[a,a,d]):
                    valid=np.isfinite(v)
                    if not np.isfinite(ref):
                        print(name,label,'rejected',sum(~valid),'pass',valid.mean()<.1)
                        continue
                    y=v[valid]/ref-1
                    rms=np.sqrt(np.mean(y*y))
                    half=1.96*(y*y).std(ddof=1)/np.sqrt(len(y))/(2*rms)
                    print(name,label,'avail misses bias rms half q025 q975 pass',sum(valid),sum(abs(y)>.05)+sum(~valid),
                          *np.round([np.mean(y),rms,half,*np.quantile(y,[.025,.975])],7),rms<.05 and valid.mean()>=.95)
if __name__=='__main__':main()
