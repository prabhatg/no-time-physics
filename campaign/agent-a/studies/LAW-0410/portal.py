"""Rebuild the 3221 content. All logs in threshold matching are natural logs."""
from flow import *
from data import interp
from scipy.special import ndtri,ndtr,logsumexp
from scipy.stats import qmc
from scipy.optimize import brentq

class Portal(Spec):
    def __init__(self):
        super().__init__('3221')
        g=(2,2,1,3)
        ferm=[('W',3,x) for x in [(2,1,c.q/9,3),(1,2,c.q/9,3),(2,1,c.q,1),(1,2,c.q,1)]]
        val=c.coefficient(g,ferm+[('C',1,(2,2,0,1)),('C',1,(1,3,4*c.q,1))])
        self.b,self.B=np.array(val[0],float),np.array(val[1:],float)
        self.M=np.column_stack((b,self.P@self.b,np.ones(3)))
        self.inv=np.linalg.inv(self.M)
        self.S=np.vstack([self.S,np.array(c.trace(g,[(2,(1,1,c.q*4/9,3))]),float)])
        self.T+=np.array([.6,1.,0])
        assert np.allclose(self.P@self.S.sum(0)+self.T,[71.4,73,75])
        self.val=val
def point(k=1):
    p=Portal()
    U,I=p.thresh(np.array([[log(k)]]))
    A=obs(np.zeros((1,3)))
    r=p.check(A[0],U[0],I[0])
    v,ok=p.solve(A,U,I,N=64)
    assert ok[0] and max(abs(display(v[0])/display(r)-1))<1e-7
    return display(r)
def summary(M):
    y,sd=interp(M)
    # u,d,s,c,b,t, CKM, e,mu,tau
    a=np.array([0,9,9,0,9,0,0,0,0,0,-1,-1,-1.])
    b=np.array([8,1,1,8,1,8,0,0,0,0,-1,-1,-1.])
    A,B=a@(y*y),b@(y*y)
    assert min(A,B)>0
    return .5*log(A/B),np.linalg.norm((a/A-b/B)*y*sd)
def control():
    p=Portal()
    print('b and B (L R X 3)')
    for row in p.val: print(*row)
    print('scalar U and I traces',p.S.sum(0),p.T)
    ref=Spec('3221',True)
    print('0408 Meloni replay',*(f'{v:.7g}' for v in display(ref.check(np.array([59.,29.6,8.50]),np.zeros(4),np.zeros(3)))))
    for k in [.5,1.,2.]:
        m,u,w,g=point(k)
        lx,sd=summary(m)
        print('k MI MU inverse alpha xportal xdata logSD pull',*(f'{v:.8g}' for v in [k,m,u,w,g,u/PL,exp(lx),sd,(lx-log(u/PL))/sd]))
def ensemble():
    p=Portal()
    alpha=ndtr(-3)
    G=qmc.Sobol(6,seed=410).random_base2(14)
    block=[]
    for s in np.split(G,32):
        U,I=p.thresh(log(2)*(2*s[:,3:4]-1))
        A=obs(ndtri(s[:,:3]))
        v,ok=p.solve(A,U,I)
        assert ok.all()
        x,y,w=v.T
        m=Z*exp(2*pi*x)
        u=Z*exp(2*pi*(x+y))
        h,r=ndtri(alpha+(1-2*alpha)*s[:,4:6]).T
        life=3.8859554e-33*w*w*u**4/((.159+np.sqrt(.00125)*h)*2.726*exp(.2*r))**2
        block.append(np.column_stack([m,u,w,life]))
    return np.vstack(block).T
def score(m,u,w,life):
    y,sd=np.array([summary(a) for a in m]).T
    mu=log(u/PL)
    z=(mu-y)/sd
    hi,lo=log(.3),log(.0001)
    fixed=-.5*z*z-log(sd)-.5*log(2*pi)
    free=(ndtr((hi-y)/sd)-ndtr((lo-y)/sd))/(hi-lo)
    for n in [8192,16384]:
        l=logsumexp(fixed[:n])-log(n)
        f=log(free[:n].mean())
        print(n,'log Z fixed free BF fixed/free ESS',*(f'{v:.7g}' for v in [l,f,exp(l-f),exp(2*logsumexp(fixed[:n])-logsumexp(2*fixed[:n]))]))
    gap=mu-y
    cdf=lambda d: ndtr((d-gap)/sd).mean()
    a,b=[brentq(lambda d:cdf(d)-p,-10,10) for p in (.025,.975)]
    print('95% predictive quantiles of log residual, 2-sided tail at 0',*(f'{v:.7g}' for v in [a,b,2*min(cdf(0),1-cdf(0))]))
    power=lambda d:cdf(a-d)+1-cdf(b-d)
    for t in (1,1.1,1.25,1.5,2):
        print('ratio, power+',t,round(power(log(t)),6),'power-',round(power(-log(t)),6))
    print('90% factor up and down',*(round(exp(brentq(lambda t:power(d*t)-.9,0,4)),6) for d in [1,-1]))
    print('aligned proton below SK',np.mean(life<2.4e34))
    for lab,col in zip(['MI','MU','inv','x','x inferred','aligned tau'],[m,u,w,u/PL,exp(y),life]):
        print(lab,*(f'{v:.7g}' for v in np.quantile(col,[.025,.5,.975])))
if __name__=='__main__':
    control()
    score(*ensemble())
