import numpy as np,sys,csv,math
from scipy.linalg import solve_triangular
from scipy.special import j0,j1
from shared import get,volume,phase
from common import intervals
from kernel import extend,straight,exact,pairs
from shape import distort,split,params

def smeared(d,e,n):
    c=(2,-4,2) if d==2 else (1,-9,16,-8)
    h=np.arange(n+1,dtype=float)
    p=(1-e)**h
    w=c[0]*p
    for k,v in enumerate(c[1:],start=1):
        p=p*(h+1-k)/k*e/(1-e)
        w=w+v*p
    return e*w

def inverse(h,a,rho,m=1):
    z=h/(-(a+m)/a)
    np.fill_diagonal(z,1.)
    return solve_triangular(z,np.eye(len(h)),unit_diagonal=True,check_finite=False)*(rho/(a+m))

def tip(R,N,h,w,e,a,rho):
    # D has extra source & sink rows. Forward vector g, backward vector b.
    k,l=R.sum(axis=0),R.sum(axis=1)
    x=np.eye(N)-R*w[h]
    g=solve_triangular(x,w[k],trans='T',unit_diagonal=True)
    b=solve_triangular(x,w[l],unit_diagonal=True)
    z=w[N]+g@w[l]
    assert np.allclose(z,w[N]+w[k]@b)
    tau=2-1/(3*np.pi)
    t=rho*8*np.pi/a**2
    raw=((k==0)&(l==0)).sum()/(3*np.pi)
    thin=e*((1-e)**(k+l)).sum()/(3*np.pi)
    return [raw,thin,t*(2*z+g@b),t*((2-tau)*z+g@b),t*g@b]

def grav(P,R,h,w,a,v):
    s,t,r=split(P)
    inner=s<.7
    past=t < -r
    # H(i,center) uses interior predecessors of center strictly above i.
    center=2*a*(1-w[R[:,past].sum(1)[past]].sum())
    Q=2*a*(1-(R[:,inner]*w[h[:,inner]]).sum(0))
    _,z,_=params(0,v)
    f=1+2*v*r[inner]**2
    ref=-18*v*np.sqrt(z)
    point=ref*(1+v*r[inner]**2)/f**2.5
    return np.array([center,ref,Q.mean(),point.mean(),Q.sum()*volume(4)/len(P),point.sum()*volume(4)/len(P)])

def bands(P,R,h,w,a,rho,d,n,r,u,emit):
    L=R&(h==0)
    U,W=straight(P)
    H=w[h]*R
    G0=inverse(H,a,rho,0)
    G=inverse(H,a,rho,1)
    Gc=inverse(H*extend(L,U),a,rho,1)
    rng=np.random.default_rng([190,d,n,r])
    z=np.exp(2j*np.pi*rng.random(n));rot=z[None,:]*z.conj()[:,None]
    Gu=inverse(H*extend(L,U*rot),a,rho,1)
    delta=np.max(abs(Gu-Gc*rot))/max(1,np.max(abs(Gc)))
    off=np.max(abs(Gc[~(R|np.eye(n,dtype=bool))]))
    assert max(delta,off)<1.e-7
    del Gu
    i,j,s,eta=pairs(P,R)
    scale=.5 if d==2 else 1/(8*np.pi)
    c=exact(d,s,W[i,j])
    y=.5*j0(np.sqrt(s)) if d==2 else -j1(np.sqrt(s))/(4*np.pi*np.sqrt(s))
    assert max(abs(c-exact(d,s,W[i,j],h=14)))<1e-9
    assert max(abs(y-exact(d,s,W[i,j],f=0)))<1e-9
    D=G0[i,j] if d==4 else 0.
    rf=(G[i,j]-D-y)/scale
    rc=(Gc[i,j]*U[i,j].conj()-D-c)/scale
    link=h[i,j]==0
    cover=rho*a*w[0]/(a+1)**2 - (rho*w[0]/a if d==4 else 0.)
    assert np.max(abs(Gc[i[link],j[link]]*U[i[link],j[link]].conj()-cover-(G0[i[link],j[link]] if d==4 else 0.)))<1e-9
    for b,mask in enumerate((eta<.5,eta>1)):
        for matched in (0,1):
            m=mask if not matched else mask&(s>.04)&(s<.16)
            if not m.any():continue
            score=lambda z:np.sqrt(np.mean(abs(z[m])**2))
            emit([d,n,r,u,b,matched,m.sum(),link[m].mean(),score(rf),score(rc),score(rc*link),rc[m].real.mean(),delta,off])

def main():
    with open('bands.csv','w') as stream,open('joint.csv','w') as joint:
        def tab(f,labels):
            writer=csv.writer(f,lineterminator='\n')
            writer.writerow(labels.split())
            def put(v):
                assert np.isfinite(v).all()
                writer.writerow(['%.10g'%x for x in v])
            return put
        b=tab(stream,'d N r design band matched pairs links rms0 rmsQ linkFloor biasQ gauge outside')
        j=tab(joint,'N r design e raw thin standard shifted deleted flat flatAvg flatAction minus targetM plus targetP centerRate targetRate avgRate avgRef actionRate actionRef')
        for d in (2,4):
            for n in ([128,256,512] if d==2 else [128,256,512,2048]):
                rho=n/volume(d)
                for r in range(12 if n<=512 else 4):
                    P,R=get(d,n,r);h=intervals(R)
                    if d==4:
                        mats=[]
                        for v in [-.18,.18]:
                            X,T=distort(P,0,v)
                            mats.append((X,T,intervals(T)))
                    for u,e in enumerate([n**(-1/3),.25,.0625,.015625]):
                        a=2*e*rho if d==2 else 4*np.sqrt(e*rho/6)
                        w=smeared(d,e,n)
                        if d==4:
                            q=tip(R,n,h,w,e,a,rho)
                            f=grav(P,R,h,w,a,0.)
                            m,p=[grav(*z,w,a,v) for z,v in zip(mats,[-.18,.18])]
                            j([n,r,u,e,*q,*f[::2],*m[:2],*p[:2],*((p-m)/.36)])
                        if n<=512 or u==0:
                            bands(P,R,h,w,a,rho,d,n,r,u,b)
                print(d,n,'complete',flush=True)
if __name__=='__main__':main()
