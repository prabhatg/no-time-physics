"""Conservative late histories via integral iteration and DESI Gaussian likelihood."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import ndtr,beta,xlogy
from scipy.optimize import brentq
from math import pi,sqrt,log,exp
from contrast import H,L,cov,m,rows
om=.315
z=np.unique(rows[:,0].astype(float))
def mapvec(d,h):
    return np.stack([{'DM_over_rs':d[:,i],'DH_over_rs':h[:,i],
                      'DV_over_rs':np.cbrt(float(t)*d[:,i]**2*h[:,i])}[lab]
                     for t,_,lab in rows for i in [np.searchsorted(z,float(t))]],axis=1)
def E(t):return sqrt(om*(1+t)**3+1-om)
baseline=mapvec(np.array([[quad(lambda x:1/E(x),0,t)[0] for t in z]]),np.array([[1/E(t) for t in z]]))
U,s,Vt=np.linalg.svd(H@L,full_matrices=False)
assert (s>1e-9).sum()==11 and s[11]<1e-12
def model(P):
    y=P@m
    def score(mu,control=False):
        r=mu@P.T
        t=np.linalg.norm(r,axis=1)
        assert min(t)>0
        best=(r@y)/t**2
        chi=np.sum((y-best[:,None]*r)**2,axis=1)
        u,v=(22-best)*t,(38-best)*t
        area=np.where(u>0,ndtr(-u)-ndtr(-v),ndtr(v)-ndtr(u))
        Z=np.exp(-chi/2)*sqrt(2*pi)*area/(16*t)
        if control:print('rank',len(y),'best %.8f sigma %.8f chi %.8f Z %.11g'%(best[0],1/t[0],chi[0],Z[0]))
        return Z
    bound=min(1.,max(exp(-18),sqrt(2*pi)*38/(16*(np.linalg.norm(y)-6))))
    return score,score(baseline,True)[0],bound
methods=[model(P@np.linalg.inv(L)) for P in (Vt[:11],np.eye(13))]
from numpy.polynomial.legendre import leggauss,legvander
h0=67.4*6.582119569e-25/3.0856775814913673e19
O=np.array([.049,.05/(93.14*.674**2)])
mass=np.array([.938272,5e-11])
kcap=np.array([1e-44,1e-61])
cap=3*O*kcap/mass**2/h0
def mesh(n):
    t,w=leggauss(n)
    v=legvander(t,n)
    # Matrix with rows for each upper limit and columns for nodal values
    R=(t[:,None]+1)*np.ones((1,n))
    R+=(v[:,2:]-v[:,:-2])@v[:,1:n].T
    R*=w/2
    starts=np.r_[-np.log1p(z[::-1]),0.]
    x=[];D=7*n+8
    W=np.zeros((D,D))
    for i,(a,b) in enumerate(zip(starts,starts[1:])):
        j=8+n*i; r=slice(j,j+n);d=(b-a)/2
        x.extend(a+d*(t+1))
        W[r]=W[i]
        W[r,r]=R*d
        W[i+1]=W[i]
        W[i+1,r]=w*d
    x=np.r_[starts,x]
    assert max(abs(W@np.exp(x)-np.exp(x)+np.exp(x[0])))<1.e-9
    return np.exp(-x),W.T
def histories(f,n=10,r=0,cool=False):
    b,W=mesh(n)
    q=f*cap
    base=.315*b**3+.685
    U=np.zeros((len(q),len(b)))
    Y=np.zeros((len(q),2,len(b)))
    back=W[:,[7]]-W
    for it in range(32):
        inv=1/np.sqrt(base+U)
        if cool:
            Y[:,0]=q.sum(1)[:,None]*(inv@back)
        else:
            factors=1+1/(1+Y/O[None,:,None]) if not r else np.full_like(Y,r)
            R=np.exp(factors@W)
            Y=q[:,:,None]*((R*inv[:,None,:])@W)/R
        V=.685-Y[:,:,7].sum(1)[:,None]+(-1 if cool else 1)*q.sum(1)[:,None]*((b**3*inv)@back)
        new=V-.685+b**3*Y.sum(1)
        err=np.max(abs(new-U))
        U=new
        if err<4e-13: break
    assert err<4e-13 and V.min()>0 and (U+base).min()>0 and Y.min()>-1e-13
    D=(b*inv)@back
    return mapvec(D[:,6::-1],inv[:,6::-1]),V[:,:8],Y[:,:,:8],U[:,:8]
Ps=[P@np.linalg.inv(L) for P in (Vt[:11],np.eye(13))]
def evidence(mu,p):
    return np.array([(score(mu)@p)/Z for score,Z,_ in methods])
def power(mu):
    out=[]
    for P in Ps:
        a=P@baseline[0]
        d=30*P@(mu[0]-baseline[0])
        D=np.linalg.norm(d-a*(a@d)/(a@a))
        out.extend([D,ndtr(D-1.644854)])
    return out
def fmt(*x):return ' '.join('%.7g'%v for v in x)
cases={'baryon':np.array([1,0]),'relic':np.array([0,1]),'joint':np.ones(2),
       'same-k':min(kcap)/kcap,'same-rate':min(kcap/mass**2)*mass**2/kcap,'bath':np.ones(2)}
def report():
    print('H0 q and heating per Hubble in rest units',fmt(h0,*cap,*(cap/O)))
    for case,f in cases.items():
        mu,V,Y,U=histories(f[None,:],cool=case=='bath')
        dv=V[0,0]-V[0,7]
        print(case,'ΔV /ref /today Yb/Ωb Yν/Ων',fmt(dv,dv/.685,dv/V[0,7],*(Y[0,:,7]/O)))
        print('endpoint lnBF',fmt(*np.log(evidence(mu,[1]))),'norm power 11 13',fmt(*power(mu)))
        for i,t in enumerate([*z[::-1],0]):
            E=np.sqrt(.315*(1+t)**3+.685+U[0,i])
            wd=(-1 if case=='bath' else 1)*(1+t)**3*(cap@f)/(3*E*V[0,i])
            print('tag',case,'%.3f'%t,fmt(V[0,i],(V[0,i]-V[0,7])/.685,wd,E))
    for a,n in [(12,6),(24,10),(48,14)]:
        t,w=leggauss(a);t=(1+t)/2;w=w/2
        print('order',a,n)
        for case,f in cases.items():
            if case=='joint':
                q=np.array(np.meshgrid(t,t)).reshape(2,-1).T
                p=np.outer(w,w).ravel()
            else:q=t[:,None]*f;p=w
            for r in ([0,1,2] if case=='joint' else [0]):
                mu=histories(q,n,r,case=='bath')[0]
                Z=evidence(mu,p)
                print('model',case,r,'live',len(p),'of',len(p),'BF lnBF',fmt(*Z,*np.log(Z)))
if __name__=='__main__':report()
