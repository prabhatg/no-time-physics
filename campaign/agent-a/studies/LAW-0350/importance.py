"""Post-score importance check. Proposal fitted on first 16 basis coefficients."""
import numpy as np
from scipy.optimize import least_squares
from scipy.special import logsumexp,ndtri
from scipy.stats import qmc
from scipy.integrate import cumulative_simpson
from likelihood import prepare,score,base,g0,M,Q,z,kind
def factor(A):
    d,U=np.linalg.eigh(A)
    return U*np.sqrt(np.maximum(d,0))
def proposal(a,m):
    x,B,F,S=prepare(64,m)
    snF= factor(S);baoF=factor(Q)
    def fun(v):
        g=g0*F[0]+a*v@F[1:17]
        h=np.exp(-1.5*x+.5*(np.log(2/M)-np.logaddexp(0,2*g)))
        d=cumulative_simpson(h*np.exp(x),x=x,initial=0)
        sn=np.r_[1,0,5*np.log10(d[4::4]/np.expm1(x[4::4]))]
        dm=B@d;dh=B@h
        r=np.where(kind=='DM_over_rs',dm,np.where(kind=='DH_over_rs',dh,(dm**2*z*dh)**(1/3)))
        scale=-(r@Q[0,1:])/(r@Q[1:,1:]@r)
        return np.r_[v,sn@snF,np.r_[1,scale*r]@baoF]
    fit=least_squares(fun,np.zeros(16),ftol=1e-10)
    assert fit.success
    d,U=np.linalg.eigh(fit.jac.T@fit.jac)
    scale=np.minimum(1.,1.20/np.sqrt(d))
    return fit.x,(U*scale)@U.T,np.sum(np.log(scale))
def lm(q):return logsumexp(q)-np.log(q.size)
print("importance alpha mu logRatio ratio ESS relSE halfLogRatio maxRefineDelta(top)")
for alpha in [.25,.8,1.6]:
    for mu in [.1,1.,4.]:
        center,C,ld=proposal(alpha,mu)
        ll=[];err=0
        for j in range(8):
            w=ndtri(qmc.Sobol(48,scramble=True,seed=348900+j).random_base2(11))
            h=w[:,:16].copy()
            w[:,:16]=center+h@C
            weight=ld+.5*((h*h).sum(1)-(w[:,:16]**2).sum(1))
            v=np.concatenate([score(u,alpha,mu) for u in np.split(w,4)])[:,0]
            q=weight-.5*(v-base[0])
            ll.append(q)
            b=np.argsort(q)[-20:]
            err=max(err,max(abs(score(w[b],alpha,mu,128)[:,0]-v[b])))
        ll=np.array(ll)
        L=lm(ll)
        ess=np.exp(2*logsumexp(ll)-logsumexp(2*ll))
        se=np.std(np.exp([lm(q)-L for q in ll]),ddof=1)/np.sqrt(8)
        print(alpha,mu,*('%.4g'%q for q in [L,np.exp(L),ess,se,lm(ll[:,:1024]),err]))
