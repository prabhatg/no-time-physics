"""Independent evaluation of the affine continuation calibration budget."""
from math import sqrt,pi,exp,log,ceil,cosh,atanh,acos,sin,cos
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh
from scipy.stats import poisson

def out(*args):
    print(' '.join(x if isinstance(x,str) else '%.11g'%x for x in args))

k=.25
v=exp(-1)*(781/840-pi/30)/45
z,U=eigh([[1+v,-1],[-1,1]],[[1,-k],[-k,1+k*k]])
a,b=U[0]**2
I=np.eye(6)
T=I.copy()
T[1:,0]=[a,sqrt(a*b),b,1,1]
h=np.arange(1,7)*(-1.)**np.arange(6)
V=T@np.hstack([I,I-2*np.outer(h,h)/(h@h)])/sqrt(2)
q=np.array([4,5,6,7,8,5,8,7,6,5,4,7],float)**2
def C(s):return (V/(1-s/q))@V.T

B,F,G=C(0),C(-4),C(-2)
D=(B-2*G+F)/8
L,U=2*B-F+35.2*D,2*B-F+48*D
m,l=.0656413936337,1.25114250128
t=sqrt((4-(m+l)**2)*(4-(m-l)**2))/(2*sqrt(1-m*m))
assert np.allclose(np.sqrt(z),[m,l],atol=1e-10,rtol=0)
for W in (D,C(4)-L,U-C(4)):
    assert np.linalg.eigvalsh(W)[0]>0
out('G C(-2) upper triangle by rows')
for i in range(6):out(*G[i,i:])
def interval(err,lo,hi):
    P=(L+U+(hi-lo)*err*I)/2
    H=(U-L+(hi+lo)*err*I)/2
    def residual(r,sgn):
        w=I[2]-r*I[1]
        return P[0]@w+sgn*sqrt(H[0,0]*(w@H@w))
    assert min(P[0,j]-sqrt(H[0,0]*H[j,j]) for j in [1,2])>0
    s=np.array([brentq(residual,0,3,args=(sign,)) for sign in (-1,1)])
    return t*s*s/(1+t*s*s)

for name,lo,hi in [('0358',20.6,27.),('joint',18.6,25.),('third',8.8,12.)]:
    def excess(err):return np.diff(interval(err,lo,hi))[0]-.05
    root=brentq(excess,0,.002,xtol=1e-15)
    out(name,'error-at-width-.05',root,*interval(root,lo,hi))
    for e in [0,.0001,.0007,.00075,.001,.0015,.002]:
        bands=interval(e,lo,hi)
        out(name,e,*bands,bands[1]-bands[0])
    if name=='joint':
        for j in [4,5]:
            W=(U-L+.00075*(hi+lo)*I)/2
            r=sqrt(W[0,0]*W[j,j])
            p=(U+L)[0,j]/2
            out('joint wave response at .00075',j,p-r,C(4)[0,j],p+r)
        assert excess(.00075)<0
e=.00075
R=max(np.max(np.sum(abs(x-np.diag(x.diagonal())),axis=1)) for x in (B,F,G))
out('common budget, row norm, raw error alone, max phase rad/cycles alone, half raw, half phase cycles',
    e,R,e/8.5,acos(1-e/R),acos(1-e/R)/(2*pi),e/17,acos(1-e/(2*R))/(2*pi))
for j,alpha,deg,gain in [(4,pi/2,1,2/47),(5,2*pi/3,2,sqrt(3)/24)]:
    def cost(x):return deg*log((47-2*cos(x))/45)
    step=1.e-5
    assert abs((cost(alpha+step)-cost(alpha-step))/(2*step)-gain)<1.e-9
    dp=(V*(8*q/(q+4)**2))@V.T
    def strained(y,axis):
        return C(-4/(1+2*y*axis))
    vals=[((strained(step,d)-strained(-step,d))/(2*step))[0,j] for d in [1,-1,0]]
    assert np.max(np.abs(np.array(vals)-np.array([1,-1,0])*dp[0,j]))<1.e-8
    out('channel gain, normalized response at -4, signed strain +/-/zero',j,gain,F[0,j],*vals)
out('step pion radius squared and fractional shortfall',6*(.1973269804/.775)**2,1-6*(.1973269804/.775)**2/.429)
D=.425
out('eta, lab span / host at fixed proper .425, mean fixed proper, mean fixed lab for 2^20 host density')
for eta in [0.,atanh(.9983),26.]:
    out(eta,D*cosh(eta),2**20*D**4,2**20*(D/cosh(eta))**4)
for pct in [15,5,1]:
    A=(100-pct)**4
    Bp=(100+pct)**4
    den=100**4
    f=lambda x:x*log(x)-x+1
    bound=log(40)/min(f(A/den),f(Bp/den))
    out('percent, sufficient mean, density times proper span^4',pct,bound,bound*24/pi)
    for mu in [1,10,100,1000,10000,100000,2**20*D**4]:
        lo,hi=ceil(A*mu/den),int(Bp*mu/den)
        miss=poisson.cdf(lo-1,mu)+poisson.sf(hi,mu)
        out('mean pass miss',mu,max(0,1-miss),min(1.,miss))
