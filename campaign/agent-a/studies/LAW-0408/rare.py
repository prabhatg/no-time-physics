"""Exploratory importance integration for an extraordinarily small null likelihood.
Keep the registered priors. Optimize only a proposal. Check the dominant region with DOP853.
"""
from decay import *
from scipy.optimize import minimize
from scipy.stats import multivariate_normal
m=Spec('421')

def calc(z,h,r,L,N=32):
    U,I=m.thresh(log(2)*L)
    val,ok=m.solve(obs(z),U,I,N=N)
    x,y,w=val.T
    tau=life(w,Z*exp(2*pi*(x+y)),.159+sigma*h,2.726*exp(.2*r))
    return -log(10)*bound/tau,ok
def integral(free):
    # start at the one-loop log-scale maximizing corner. Check every derivative.
    a=m.inv[0]+m.inv[1]
    vec=np.r_[a@m.P@m.S.T,a@m.T,0]
    L0=np.sign(vec if free else [sum(vec)])
    def f(z):
        return -calc(z[None,:],-3,-3,L0[None,:])[0][0]+.5*z@z
    res=minimize(f,np.array([1.,-4.,55.]),method='BFGS',tol=1e-5)
    Z0=res.x
    step=.01
    I=np.eye(3)*step
    H=np.array([[(f(Z0+i+j)+f(Z0-i-j)-f(Z0+i-j)-f(Z0-i+j))/(4*step**2) for i in I] for j in I])
    assert np.all(np.linalg.eigvalsh(H)>0)
    D=np.r_[-3.,-3.,L0]
    direction=np.r_[1.,1.,-L0]
    J=D+np.diag(direction*1.e-6)
    def score(Y):
        return calc(np.tile(Z0,(len(Y),1)),Y[:,0],Y[:,1],Y[:,2:])[0]
    slope=(score(D[None,:])[0]-score(J))/1.e-6
    assert np.all(slope>=-1e-7)
    rate=np.maximum(0,slope-np.r_[3.,3.,L0*0])
    limit=np.r_[6.,6.,2+L0*0]
    central=m.check(obs(Z0[None,:])[0],*(i[0] for i in m.thresh(log(2)*L0[None,:])))
    tau=life(central[2],display(central)[1],.159-3*sigma,2.726*exp(-.6))
    print('free',free,'proposal center in gauge SD',*np.round(Z0,3),'lifetime %.6g'%tau,'mode log density discrepancy %.1g'%(score(D[None,:])[0]+log(10)*bound/tau))
    for expand in [1.,1.25]:
        cov=expand*np.linalg.inv(H)
        law=multivariate_normal(mean=Z0,cov=cov)
        lam=rate/expand
        q=qmc.Sobol(3+len(D),scramble=True,seed=408+int(100*(expand-1))).random_base2(14)
        vals=[]
        for t in np.split(q,32):
            z=Z0+ndtri(t[:,:3])@np.linalg.cholesky(cov).T
            delta=t[:,3:]*limit
            offs=np.zeros_like(delta)
            j=lam>1.e-5
            C=-np.expm1(-lam[j]*limit[j])
            delta[:,j]=-np.log1p(-C*t[:,3:][:,j])/lam[j]
            offs[:,j]=np.log(lam[j]/C)-lam[j]*delta[:,j]
            offs[:,~j]=-np.log(limit[~j])
            y=D+np.where(direction==0,1,direction)*delta
            y[:,direction==0]-=1.
            h,r=y[:,0],y[:,1]
            ll,ok=calc(z,h,r,y[:,2:])
            assert np.all(ok)
            lw=-.5*((z*z).sum(1)+h*h+r*r)-2.5*log(2*pi)-2*log(ndtr(3)-ndtr(-3))-len(L0)*log(2)-law.logpdf(z)-offs.sum(1)
            vals.extend(ll+lw)
        W=np.array(vals)
        ESS=exp(2*logsumexp(W)-logsumexp(2*W))
        assert ESS>1000
        ans=(logsumexp(W)-log(len(W)))/log(10)
        print('inflation',expand,'log10 Z %.3f ESS %.0f'%(ans,ESS))
    return ans
if __name__=='__main__':
    a,b=integral(False),integral(True)
    print('log10 BF common/free %.3f inverse %.3f'%(a-b,b-a))
