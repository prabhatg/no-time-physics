"""Post-freeze variance reduction. Same target and normalized priors as portal.py."""
from portal import *
def predict(a):
    p=Portal()
    u,i=p.thresh(np.zeros((1,1)))
    m,v,*_=display(p.check(obs(np.array([a]))[0],u[0],i[0]))
    return log(v/PL)-summary(m)[0]
gradient=np.array([predict(e)-predict(-e) for e in np.eye(3)])/2
shift=-gradient*predict(np.zeros(3))/(gradient@gradient)

def check(seed):
    p=Portal()
    H=qmc.Sobol(4,seed=seed).random_base2(14)
    L=[];N=[]
    for s in np.split(H,32):
        r=ndtri(s[:,:3])
        U,I=p.thresh(log(2)*(2*s[:,3:]-1))
        v,ok=p.solve(obs(r+shift),U,I)
        assert ok.all()
        x,y,w=v.T
        m=Z*exp(2*pi*x)
        u=Z*exp(2*pi*(x+y))
        target,sigma=np.array([summary(a) for a in m]).T
        a=(log(u/PL)-target)/sigma
        b=-r@shift-shift@shift/2
        L.extend(np.exp(-a*a/2+b)/sigma/np.sqrt(2*pi))
        N.extend(ndtr(a)*np.exp(b))
    return np.mean(L)*log(3000),2*np.mean(N),sum(L)**2/(np.array(L)@L)
def repeat():
    print('tilt in standard errors',*(f'{v:.5g}' for v in shift))
    v=np.array([check(i) for i in range(410,414)])
    for row in v:print('fixed/free, two-sided p, ESS',*(f'{x:.7g}' for x in row))
    print('mean and replicate SD',*(f'{x:.6g}' for x in np.r_[v[:,:2].mean(0),v[:,:2].std(0,ddof=1)]))
    print('free/fixed',round(1/v[:,0].mean(),5))
    # Verify that the log-uniform integral error is negligible for all draws in range.
    for m in [1e7,1e9,1e12]:
        t,s=summary(m)
        assert min(t-log(1e-4),log(.3)-t)>30*s
if __name__=='__main__': repeat()
