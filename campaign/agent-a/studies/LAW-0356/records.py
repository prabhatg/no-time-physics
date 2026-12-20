"""Count-only, correlated instruments on identical two-event cells."""
from math import pi,exp,sqrt,log
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import t,norm,chi2

N,B=524288,256
X=[-.01,0.,.01]
C=pi/24
rng=np.random.default_rng(356601)
def sample(x):
    m=rng.binomial(N,.5/np.e)
    T,L=exp(3*x),exp(-x)
    a=(rng.random((4,2,m))-.5)*np.array([T,L,L,L])[:,None,None]
    d=a[:,0]-a[:,1]
    hit=np.count_nonzero(d[0]**2<d[1]**2+d[2]**2+d[3]**2)
    t,u,y,z=a.reshape(4,-1)
    w=y*y+z*z
    axis=u*u+w
    roof=.46*T-t
    top=(roof>0)&(axis<roof**2)
    low=t+.46*T
    clock=top&(low>0)&(axis<low**2)
    start=t+.27*T
    tail=top&(start>0)
    A=tail&((u-.16*L)**2+w<start**2)
    D=tail&((u+.16*L)**2+w<start**2)
    assert not np.any((A|D)&~clock)
    return [m,hit,*[int(s.sum()) for s in [clock,A,D,A&D]]]
def radial(r):
    v=4*pi*r*r-6*pi*r**3+8*r**4-r**5
    if r<=1:return v
    assert r<sqrt(2)
    def cap(s):
        c=sqrt(r*r-s*s)
        return (1-s)*(2*pi-8*c+2*c*c)
    return v-6*r*quad(cap,1,r,epsabs=1e-13)[0]
def population(x):
    T,L=exp(3*x),exp(-x)
    k=L/T
    p=1-quad(lambda r:radial(r)*(1-k*r)**2,0,1/k,points=[1.] if k<1 else None)[0]
    Y,b=.73*T,.16*L
    # Independent cone overlap quadrature. Positive axial half only.
    def section(s):
        lo=max(0.,(s*s-b*b-(Y-s)**2)/(2*b))
        hi=min(s-b,Y-s)
        lo=min(lo,hi)
        return 2*pi*((Y-s)**2*lo-lo**3/3+s*s*(hi-lo)-((hi+b)**3-(lo+b)**3)/3)
    j=quad(section,b,Y,points=[(Y*Y+b*b)/(2*Y),(Y+b)/2])[0]
    assert abs(j-C*(Y-b)**4*(1+2*b/Y))<1e-12
    return [p,C*(.92*T)**4,C*(Y*Y-b*b)**2,j]
def invert(c):
    m,hit,clock,A,D,j=c
    p=hit/m
    M=(A+D)/(4*m)
    ratio=2*j/(A+D)
    if not (0<ratio<1 and clock>0 and p>0):return None
    z=brentq(lambda r:(1-r)**2*(1+2*r)/(1+r)**2-ratio,0.,1.)
    return np.log([(clock/(2*m*C))**.25,2*(M/C)**.25*z/sqrt(1-z*z),p])
def measure(g):
    vals=np.stack([invert(r) for r in g])
    t,l,p=vals[2]-vals[0]
    return np.r_[t,l,p,(t-l)/4,p/t,-p/(3*l),4*p/(3*(t-l)),np.exp(vals[[0,2],:2]-vals[1,:2]).ravel()]
def collect():
    probs=np.array([population(x) for x in X])
    print('x p clock marginal overlap')
    for x,r in zip(X,probs):print(x,*['%.10g'%a for a in r])
    slope=log(probs[2,0]/probs[0,0])/.06
    target=(-29/21)/probs[1,0]/3
    print('finite slope and derivative','%.10g %.10g'%(slope,target))
    records=np.array([[sample(x) for _ in range(B)] for x in X])
    print('x n2 active clock left right both silentFrac missingBatches')
    sums=records.sum(axis=1)
    for x,r,s in zip(X,records,sums):
        misses=sum(invert(row) is None for row in r)
        print(x,*s,'%.9g'%(1-s[1]/(N*B)),misses)
    def red(Q):
        m,h,c,a,b,j=Q.T
        return np.array([h/m,c/(2*m),(a+b)/(4*m),j/(2*m)]).T
    se=red(records.reshape(-1,6)).reshape(3,B,4).std(axis=1,ddof=1)/sqrt(B)
    z=(red(sums)-probs)/se
    print('residuals in SE units')
    for k in z:print(*['%.5f'%v for v in k])
    v=measure(sums)
    loo=np.stack([measure(sums-r) for r in records.transpose(1,0,2)])
    sd=loo.std(axis=0)*sqrt(B-1)
    cutoff=t.ppf(.975,B-1)
    print('estimate se approx95lo approx95hi')
    for tag,y,s in zip('dlogT dlogL dlogP dAspect slopeT slopeL slopeAspect tMinus lMinus tPlus lPlus'.split(),v,sd):
        print(tag,*['%.9g'%d for d in (y,s,y-cutoff*s,y+cutoff*s)])
    print('correlation dlogT dlogL dlogP')
    for a in np.corrcoef(loo[:,:3].T):print(*['%.6g'%s for s in a])
    print('power versus zero, approximate cells per setting for .8 at fixed batch count')
    # Direct noncentral t tails, avoiding instability near unit power.
    def power(d):
        def kernel(r):
            u=cutoff*sqrt(r/(B-1))
            return (norm.cdf(d-u)+norm.cdf(-d-u))*chi2.pdf(r,B-1)
        return quad(kernel,0.,3*(B-1),epsabs=1e-12)[0]
    needed=brentq(lambda d:power(d)-.8,0,8)
    for y,s in zip([.06,-.02,.06*slope],sd):
        print('%.9g %.7g'%(power(abs(y/s)),N*B*(needed*s/y)**2))
    print('primary relative error, relative 95 halfwidth','%.8g %.8g'%(abs(v[6]/target-1),cutoff*sd[6]/abs(target)))
    print('combined cancellation under common log stretch +.004', '%.7g'%(((v[0]+.004)-(v[1]+.004))/4))
if __name__=='__main__':collect()
