import numpy as np
from common import sample,diamonds
from math import pi
def calibration():
    # C_n in a unit-duration interval. Mark two middle vertices.
    rng=np.random.default_rng(185609)
    N=32768
    def point():
        v=rng.normal(size=(3,N))
        s=(rng.random(N)**.25)/2
        v*=s*rng.random(N)**(1/3)/np.linalg.norm(v,axis=0)
        return np.vstack([np.where(rng.random(N)<.5,s,1-s),v])
    def apart(u,v):
        z=u-v
        return (z[0]**2<np.sum(z[1:]**2,axis=0))
    parts=[]
    for i in range(64):
        a=point();b=point()
        sq=np.sum((a[1:]-b[1:])**2,axis=0)/4
        ok=apart(a,b)
        cc=[]
        for j in range(2,6):
            if j>2:
                p=point()
                ok&=apart(a,p)&apart(b,p)
            cc.append(j*(j-1)/2*(ok*sq).mean())
        parts.append(cc)
    np.savetxt('calibration.dat',parts,fmt='%.13g')
def probe(P,R):
    E,L,n=diamonds(R)
    x=E[L[:,0],0];y=E[L[:,1],1]
    a=E[L[:,0],1];b=E[L[:,2],1]
    assert np.array_equal(E[L[:,3],1],y) and np.array_equal(E[L[:,2],0],x)
    assert np.all(n>=2)
    X=P[y]-P[x];Y=(P[a]-P[b])/2
    Ae=Y[:,0,None]*X[:,1:]-X[:,0,None]*Y[:,1:]
    d=P.shape[1]
    ee=np.sum(Ae**2,axis=1)
    bb=np.zeros_like(ee)
    cols=[ee]
    def area(i,j):return Y[:,i]*X[:,j]-Y[:,j]*X[:,i]
    def curl(A):return A[L[:,0]]+A[L[:,1]]-A[L[:,2]]-A[L[:,3]]
    rng=np.random.default_rng(185610)
    phi=rng.normal(size=len(P))
    i,j=E.T
    def insert(u,v):return (P[i,u]*P[j,v]-P[j,u]*P[i,v])/2
    assert np.allclose(curl(insert(0,1)+phi[j]-phi[i]),Ae[:,0],atol=1e-11,rtol=0)
    if d==4:
        B=np.cross(Y[:,1:],X[:,1:])
        bb=(B**2).sum(1)
        assert abs((Ae*B).sum(1)).max(initial=0)<1e-11
        assert np.all(ee>=bb-1e-12)
        u=P[:,0]-P[:,1]
        phases=(P[j,2]-P[i,2])*np.sin((u[j]+u[i])*pi/2)*np.sinc((u[j]-u[i])/2)/pi
        boosting=(5*area(0,2)-3*area(1,2))/4
        cols=[ee/3,bb/3,area(0,2)**2,boosting**2,curl(phases)**2,(ee+bb)/3]
    y=np.stack(cols,axis=1)
    for key,w in [('bare',(n==2).astype(float)),('smear',.75**(n-2))]+([('n'+str(k),(n==k).astype(float)) for k in [3,4,5]] if d==4 else []):
        r=w@y
        # The long link statistic weights probes by total quadratic response.
        long=float(w@(y[:,-1]*(X[:,0]>.5)))
        yield key,[len(P),len(E),len(L),sum(w),*r,long]
if __name__=='__main__':
    calibration()
    with open('responses.dat','w',buffering=1) as f:
        for d in [2,4]:
            for typ,sizes,R in [('poisson',[128,512,2048],24),('fixed',[81,256,625],12)]:
                for N in sizes:
                    for rep in range(R):
                        for name,row in probe(*sample(d,N,rep,typ)):
                            print(d,typ,N,rep,name,*('%.13g'%z for z in row),file=f)
