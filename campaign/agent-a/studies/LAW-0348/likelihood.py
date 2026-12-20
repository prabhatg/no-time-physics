"""Conditional Model 2. Compare integrated profile scores, not fitted best seeds."""
import json,numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.stats import qmc
from scipy.special import ndtri,logsumexp
from functools import lru_cache
data=json.load(open("normal.json"))
z=np.array(data["z"]);kind=np.array(data["kind"])
Q=np.array(data["bao"])
M=.315;g0=np.arctanh(1-M)
@lru_cache(None)
def prepare(n,mu):
    x=np.linspace(0,1.25,4*n+1)
    B=CubicSpline(x,np.eye(len(x)))(np.log1p(z))
    f=[np.exp(-mu*x*x/2)]
    for i in range(1,49):f.append(f[-1]*x*np.sqrt(mu/i))
    return x,B,np.array(f),np.array(data[str(n)])
def score(w,alpha,mu,n=64):
    x,B,F,S=prepare(n,mu)
    if mu:
        G=g0*F[0]+alpha*(w@F[1:])
        inv=np.exp(-1.5*x+.5*(np.log(2/M)-np.logaddexp(0,2*G)))
    else:inv=np.ones((1,len(x)))/np.sqrt(M*np.exp(3*x)+1-M)
    chi=cumulative_simpson(inv*np.exp(x),x=x,axis=1,initial=0)
    sn=np.column_stack((np.ones(len(inv)),np.zeros(len(inv)),5*np.log10(chi[:,4::4]/np.expm1(x[4::4]))))
    sn2=np.sum((sn@S)*sn,axis=1)
    dm=chi@B.T;dh=inv@B.T
    model=np.where(kind=='DM_over_rs',dm,np.where(kind=='DH_over_rs',dh,(dm**2*z*dh)**(1/3)))
    den=np.sum((model@Q[1:,1:])*model,axis=1)
    scale=-(model@Q[0,1:])/den
    bao2=Q[0,0]-scale**2*den
    assert np.all(scale>0) and np.all(np.isfinite(sn2+bao2))
    return np.column_stack((sn2+bao2,sn2,bao2,scale))
base=score(None,0,0)[0]
if __name__=="__main__":
    print("conditional baseline total SN BAO c/(H0rd)",*(round(float(x),6) for x in base))
    print("grid alpha mu logRatio ratio ESS relativeSE minChi2 qmcHalfLogRatio maxDeltaChi2 pass")
    report=[]
    for alpha in [.25,.8,1.6]:
        for mu in [.1,1.,4.]:
            results=[];err=0.
            for j in range(8):
                W=ndtri(qmc.Sobol(48,scramble=True,seed=34800+j).random_base2(12))
                v=np.concatenate([score(w,alpha,mu) for w in np.split(W,8)])
                results.append(v)
                err=max(err,np.max(abs(v[:64,0]-score(W[:64],alpha,mu,128)[:,0])))
            v=np.array(results)
            ll=-.5*(v[:,:,0]-base[0])
            def lm(q):return logsumexp(q)-np.log(q.size)
            L=lm(ll)
            ess=np.exp(2*logsumexp(ll)-logsumexp(2*ll))
            se=np.std(np.exp([lm(q)-L for q in ll]),ddof=1)/np.sqrt(8)
            ok=(L>=-3 and ess>=30 and se<=.5)
            print(alpha,mu,*('%.6g'%x for x in (L,np.exp(L),ess,se,v[:,:,0].min(),lm(ll[:,:2048]),err)),bool(ok))
            for j,q in enumerate(ll):
                best=v[j,np.argmax(q)]
                report.append([alpha,mu,j,lm(q),*best])
    np.savetxt("replicates.csv",report,fmt="%.7g",delimiter=",",header="alpha,mu,replicate,logRatio,bestTotal,SN,BAO,scale")
