"""Order counting of directions. Only marked counts and ONE energy ratio reach read()."""
import numpy as np
rng=np.random.default_rng(37337)
N=1024
edges=np.array([.02,.05,.15,.3,.5])
def emit(w,y,drift,stretch,scale=1.):
    s=w*y
    t=w-s
    e=1-t
    c=2*s*t/(e*(1-s))-1
    r=.5*(1+.01*stretch)
    tau=1.2/(1+.0002*drift)
    # Every interval has an independent color. Unit count is per color.
    v=np.array([64.,1-r*r,49-r*r,12.,12.,9-r*r-4+4*r*c,tau*tau])
    assert min(v)>0
    return e,(scale**2*v)**2
def read(count,e):
    a,b,d,f,g,h,k=np.sqrt(count.T)
    T=np.sqrt(a)
    tau=np.sqrt(k)/T
    t=(a+b-d)/(2*T)
    v=(a+f-g)/(2*T)
    r=np.sqrt(t*t-b)
    R=np.sqrt(v*v-f)
    c=(h-(v-t)**2+r*r+R*R)/(2*r*R)
    q=(1+c)/2
    s=e*q/(1-e+e*q)
    w=s+1-e
    y=s/w
    j=np.searchsorted(edges,y,side='right')-1
    ok=(abs(c)<=1)&(w>=.25)&(w<=.75)&(j>=0)&(j<4)
    return tau,r/T,w,y,j,ok
def run():
    print('unit attempts duration radius both bin joint all-invalid-angular max accepted |w err| |y err|')
    for mu in (10**4,10**8,10**12):
        ans=np.zeros(7,dtype=int)
        errs=np.zeros(2)
        for w in (.3,.5,.7):
            for j,y in enumerate([.035,.10,.225,.4]):
                for drift in [0,1]:
                    for stretch in [0,1]:
                        e,V=emit(w,y,drift,stretch)
                        assert np.allclose(emit(w,y,drift,stretch,2)[1]/16,V,rtol=1e-15,atol=0)
                        raw=rng.poisson(mu*V,(N,len(V)))
                        with np.errstate(invalid='ignore',divide='ignore'):
                            a,b,W,Y,J,ok=read(raw,e)
                        t=np.isfinite(a)&((a<.15*.9999)==drift)
                        l=np.isfinite(b)&((b>1.005/16)==stretch)
                        accepted=ok&(J==j)
                        ans+=[N,t.sum(),l.sum(),(t&l).sum(),accepted.sum(),(t&l&accepted).sum(),(~ok).sum()]
                        errs=np.maximum(errs,[np.max(abs(W[ok]-w),initial=0),np.max(abs(Y[ok]-y),initial=0)])
        print(mu,*ans,'%.9f %.9f'%tuple(errs))
        if mu==10**12:
            print('forecast status',ans[3]/ans[0]>.99,ans[4]/ans[0]>.99)
            assert min(ans[3:5])/ans[0]>.99
if __name__=='__main__':run()
