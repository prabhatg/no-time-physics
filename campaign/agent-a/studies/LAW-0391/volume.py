"""Actual growing cone. Reference normalization and dust initial moments from 0185."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import ndtr,beta,xlogy
from scipy.optimize import brentq
from math import pi,sqrt,log,exp
from contrast import H,L,cov,m,rows
om=.315
z=np.unique(rows[:,0].astype(float))
def ref(s,y):
    return 2/np.sqrt(1+(1-om)/om*s**6)*np.array([s**8,y[0],2*y[1],3*y[2]])
sol=solve_ivp(ref,[0,1],[0.]*4,method='DOP853',rtol=1e-12,atol=1e-14)
assert sol.success
Vref=4*pi*sol.y[3,-1]/3
B=3*(1-om)/om*sqrt(Vref)
print('Vref and B %.10f %.10f'%(Vref,B))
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
def simulation(n,seed,N,init=False,fixed=False,free=False):
    g=np.random.default_rng(seed)
    width=B*g.uniform(0,2,N) if free else np.ones(N)
    a=.25
    i0,i1,i2,i3=[np.full(N,a**4*(2*sqrt(a))**(j+1)*beta(9,j+1)) for j in range(4)]
    V=4*pi*i3/3
    S=width*np.sqrt(V)*g.standard_normal(N)*int(init)
    coord=np.zeros(N)
    path=np.zeros((N,7));h=path.copy()
    live=np.ones(N,bool)
    tags=[a,*1/(1+z[::-1]),1.]
    for j in range(8):
        step=log(tags[j+1]/tags[j])/n
        for k in range(n):
            H2=a**-3+((1-om)/om if fixed else S/(3*V))
            live&=H2>0
            inv=np.sqrt(1/np.where(live,H2,a**-3))
            if j and k==0:
                h[:,7-j]=inv
                path[:,7-j]=coord
            u=step*inv/a
            w=(a*exp(step/2))**4*u
            i3+=u*(3*i2+u*(3*i1+u*(i0+w/4)))
            i2+=u*(2*i1+u*(i0+w/3))
            i1+=u*(i0+w/2)
            i0+=w
            coord+=u
            a*=exp(step)
            new=4*pi*i3/3
            assert np.all(new>=V)
            S+=width*np.sqrt(new-V)*g.standard_normal(N)
            V=new
    assert abs(a-1)<1e-10
    if not fixed:live&=1+S/(3*V)>0
    mu=mapvec((coord[live,None]-path[live])/sqrt(om),h[live]/sqrt(om))
    if fixed:
        print('constant grid',n,'max relative error %.6g'%np.max(abs(mu/baseline-1)))
        return
    return mu
def run(n,seed,nblocks,init=False,free=False):
    sims=[simulation(n,a,16384,init,free=free) for a in np.random.SeedSequence(seed).spawn(nblocks)]
    mu=np.vstack(sims)
    N=16384*nblocks
    p=len(mu)/N
    print('steps seed randomStart free N live crash fraction SE',n,seed,init,free,N,len(mu),N-len(mu),'%.7f %.4g'%(p,sqrt(p*(1-p)/N)),flush=True)
    for score,Z0,bound in methods:
        w=score(mu)
        assert np.all((w>=0)&(w<=bound))
        for label,size in [('all',N),('live',len(w))]:
            y=w.sum()/size/bound
            def equation(t):
                return size*(xlogy(y,y/t)+xlogy(1-y,(1-y)/(1-t)))-log(20)
            upper=bound*brentq(equation,max(y,1e-30),.999999999,xtol=1e-17)
            ess=w.sum()**2/(w@w) if w.max()>0 else 0
            mean=w.sum()/size
            se=sqrt(((w@w)/size-mean**2)/(size-1))
            print(label,'Z %.5g SE %.4g ESS %.4g BF %.5g upper95 %.5g BF95 %.5g'%(mean,se,ess,mean/Z0,upper,upper/Z0))
if __name__=='__main__':
    for n in [8,32,128]:simulation(n,390001,2,fixed=True)
    run(32,390001,64)
    run(8,390002,8)
    run(128,390003,8)
    run(32,390004,8,True)
    run(32,390005,16,free=True)
