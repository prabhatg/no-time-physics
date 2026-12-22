"""Exploratory replacement for a wideband polarity inverter.
Extra matched section at port two, .98 amplitude, pi only at 1.5 GHz."""
from circuit import *
from scipy.stats import norm as gauss
def extra(p,b,delay,atten=.98,dual=False):
    j=star(b,True)
    P=blocks(p)
    u=atten*np.exp(-W*delay/1000)
    for k in ([3,10] if dual else [3]):
        P[:,k,1,:]*=u[:,None]
        P[:,k,:,1]*=u[:,None]
    h=(P@j[:,:28,:].reshape(N,14,2,30)).reshape(N,28,30)
    a=np.linalg.solve(np.eye(28)-h[:,:,:28],h[:,:,28:])
    return j[:,28:,28:]+j[:,28:,:28]@a
def calibrated(p,ps):
    return [(extra(p,b,ps)-transfer(p,b,True))[:,1,0] for b in [0,1]]
if __name__=='__main__':
    for l in [100,200]:
        p=line(l)
        y=calibrated(p,1000/3)
        reference=templates(p,True)
        print('line separation halfwave',l,fmt(rms(y[1]-y[0])))
        assert np.max(abs(extra(p,0,1000/3,dual=True)-extra(p,1,1000/3,dual=True)))<1e-12
        for offset in [0,10,50,100,200]:
            z=calibrated(p,1000/3+offset)
            for lab,t in [('model',y),('ideal',reference)]:
                u,v=[projection(x,t) for x in z]
                print(lab,'offset score0 score1 size power',fmt(offset,u,v,gauss.cdf(u/.01),gauss.cdf(v/.01)))
