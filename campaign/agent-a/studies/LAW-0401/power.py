"""Prospective checks in log mass. No observed pole value or fit."""
from predict import *
from scipy.special import ndtr
# Equal resources. Future instrument standard error 1%, plus a short-distance scan proxy.
d=inputs()
c=sample(d)
alt=sample(d,split=True)
center=np.log(run(ref)[0,0])
q=np.log(c[:,0])-center
w=np.log(alt[:,0])-center
def calc(err,shifts):
    def cdf(a):return ndtr((a-q)/err).mean()
    left,right=[brentq(lambda x:cdf(x)-p,-1,1) for p in [.025,.975]]
    def prob(delta):
        return cdf(left-delta)+1-cdf(right-delta)
    print('error bounds P0 P07 d90','%.7f %.7f %.7f %.7f %.7f %.7f'%(
        err,left,right,prob(0),prob(.07),brentq(lambda a:prob(a)-.9,0,.4)))
    if shifts:
        for x in [0.,.07,-.07]:
            common=norm.pdf(x,q,err).mean()
            split=norm.pdf(x,w,err).mean()
            free=norm.pdf(x,q,np.hypot(.10,err)).mean()
            print('design log displacement, Zcommon/Zsplit Zcommon/Zfree','%.6f %.6f %.6f'%(x,common/split,common/free))
calc(.010,True)
calc(.050/np.exp(center),False)
# High-scale hypercharge sensitivity: IR inverse transfer.
sig=np.log(c[:,0]).std()
ideal=np.log(c[:,1]).std()
maxsig=.07/brentq(lambda z:power(z)-.9,1,6)
print('maximum independent theory log allowance for 90% power')
for t in [0.,.05,1.,2.]:
    print('%.3f %.7f'%(t,np.sqrt(max(0,maxsig**2-ideal**2-(t/np.exp(center))**2))))
print('one extra split direction derivative per .0001 around zero')
eps=np.zeros(11)
eps[-1]=1e-6
print('%.7f'%((run(ref+eps)[0,0]-run(ref-eps)[0,0])*50))
print('upper forecast log mass width at present mixing',round(sig,6))
print('largest paired difference in first and second scramble intervals in GeV')
second=sample(inputs(402))
print('%.6f'%max(abs(np.quantile(c[:,0],[.025,.975])-np.quantile(second[:,0],[.025,.975]))))
