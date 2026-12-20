"""Nested cone Gaussian limit. Scores integrate over paths, never maximize over draws."""
import numpy as np
from likelihood import prepare,base,z,kind,Q,M
from scipy.integrate import cumulative_simpson,quad
from scipy.interpolate import interp1d
from scipy.optimize import least_squares
from scipy.special import ndtri,logsumexp
from scipy.stats import qmc,chi2,ncx2
from functools import lru_cache
def V(x):
    def integrand(s):
        return np.exp(-3*s)/np.sqrt(M*np.exp(3*s)+1-M)*quad(
            lambda u:np.exp(u)/np.sqrt(M*np.exp(3*u)+1-M),x,s)[0]**3
    return 4*np.pi/3*quad(integrand,x,20,epsabs=1e-13)[0]
def factor(A):
    d,U=np.linalg.eigh(A)
    return U*np.sqrt(np.maximum(d,0))
@lru_cache(None)
def setup(n,k):
    x,B,_,S=prepare(n,0)
    q=np.linspace(0,1.25,k+1)
    v=np.array([V(t) for t in q])
    R=np.triu(np.ones((k,k)))*np.sqrt(np.diff(v[0]/v))[:,None]
    P=interp1d(q,np.column_stack((np.zeros(k),R)))
    return q,v,R,x,B,S,P(x),P(np.log1p(z)),factor(S),factor(Q)
def calc(w,a,n=64,fit=False,power=False):
    k=w.shape[-1]
    q,v,R,x,B,S,T,U,A,F=setup(n,k)
    knots=np.column_stack((np.full(len(w),1-M),1-M+a*w@R))
    slope=np.diff(knots)/q[1]
    xm=np.clip(np.log(np.maximum(-slope/(3*M),1e-80))/3,q[:-1],q[1:])
    lo=(M*np.exp(3*xm)+knots[:,:-1]+slope*(xm-q[:-1])).min(1)
    ok=lo>0
    h=1/np.sqrt(np.maximum(1e-12,M*np.exp(3*x)+1-M+a*w@T))
    d=cumulative_simpson(h*np.exp(x),x=x,axis=1,initial=0)
    sn=np.column_stack((np.ones(len(w)),np.zeros(len(w)),5*np.log10(np.maximum(1e-25,d[:,4::4]/np.expm1(x[4::4])))))
    dm=d@B.T
    dh=1/np.sqrt(np.maximum(1e-12,M*(1+z)**3+1-M+a*w@U))
    m=np.where(kind=='DM_over_rs',dm,np.where(kind=='DH_over_rs',dh,np.cbrt(dm*dm*z*dh)))
    if power:return m,ok
    den=((m@Q[1:,1:])*m).sum(1)
    sc=np.maximum(0,-(m@Q[0,1:])/den)
    if fit:return np.r_[w[0],sn[0]@A,np.r_[1,sc[0]*m[0]]@F,min(0,lo[0]-.01)*1e4]
    return np.where(ok,((sn@S)*sn).sum(1)+Q[0,0]-den*sc**2,np.inf)
def lm(v):return logsumexp(v)-np.log(v.size)
def sample(k,a):
    fit=least_squares(lambda w:calc(w[None],a,fit=True),np.zeros(k),max_nfev=500)
    assert fit.success
    d,U=np.linalg.eigh(fit.jac.T@fit.jac)
    scale=np.minimum(1.,1.18/np.sqrt(d))
    C=(U*scale)@U.T
    ll=[];powers=[];valid=[];refine=[]
    b=calc(np.zeros((1,k)),0,power=True)[0][0]
    P=Q[1:,1:];cut=chi2.ppf(.95,12)
    for j in range(8):
        h=ndtri(qmc.Sobol(k,scramble=True,seed=35310+j).random_base2(11))
        w=fit.x+h@C
        weight=np.log(scale).sum()+.5*((h*h).sum(1)-(w*w).sum(1))
        v=np.concatenate([calc(t,a) for t in np.split(w,8)])
        l=weight-.5*(v-base[0])
        ll.append(l)
        ind=np.argsort(l)[-24:]
        refine.append(np.max(abs(calc(w[ind],a,128)-v[ind])))
        m,ok=calc(h,a,power=True)
        valid.append(ok.mean())
        m=m[ok]
        nc=base[-1]**2*(((m@P)*m).sum(1)-(m@P@b)**2/(b@P@b))
        powers.append(ncx2.sf(cut,12,np.maximum(nc,0)).mean())
    ll=np.array(ll)
    L=lm(ll)
    ess=np.exp(2*logsumexp(ll)-logsumexp(2*ll))
    reps=np.exp([lm(q)-L for q in ll])
    se=np.std(reps,ddof=1)/np.sqrt(8)
    score=2-2*L
    pr=np.mean(powers);pe=np.std(powers,ddof=1)/np.sqrt(8)
    print(k,a,*('%.6g'%q for q in [L,score,score-2*np.log1p(2.365*se),score-2*np.log1p(-2.365*se),ess,se,max(refine),np.mean(valid),pr,2.365*pe]),'resolved' if ess>=100 and se<=.1 else 'weak',flush=True)
    return L,reps
if __name__=='__main__':
    print('LCDM total SN BAO scale',*('%.8g'%i for i in base))
    print("V H0^4",*('%.9g'%i for i in setup(64,8)[1]))
    print('k alpha logLR penaltyScore lower upper ESS relSE refineMax valid power powerHalfwidth')
    for k in [8,16]:
        assert abs(calc(np.zeros((1,k)),0)[0]-base[0])<1e-5
        v=[sample(k,a) for a in [.02,.05,.1,.2,.4,.685,1.]]
        y=np.mean([np.exp(l)*r for l,r in v],axis=0)
        print("mixture LR,score,relativeSE",*('%.7g'%i for i in (y.mean(),2-2*np.log(y.mean()),y.std(ddof=1)/np.sqrt(8)/y.mean())))
