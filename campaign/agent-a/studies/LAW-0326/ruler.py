import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(32695)
def clocks(m,r):
    return np.sqrt(1-2*m/np.array([r,2*r]))
def length(a,b):
    u=(1-(a/b)**2)/(1-.5*(a/b)**2)
    if not 0<=u<1:return np.nan
    return quad(lambda x:(1-u/x)**(-.5),1,2)[0]
def exact(u):
    def primitive(x):return np.sqrt(x*(x-u))+u*np.log(np.sqrt(x)+np.sqrt(x-u))
    return primitive(2)-primitive(1)
raw=[];med=[]
for e in [-.1,0,.1,.15]:
    q=clocks(1+e,6)
    assert np.array_equal(q,clocks(2*(1+e),12))
    true=exact((1+e)/3)
    assert abs(length(*q)-true)<1e-12
    Y=rng.poisson(q*250*4096,size=(128,2))
    pred=np.array([length(a,b) for a,b in Y])
    raw.append(np.c_[np.full(128,e),Y,pred])
    med.append(np.nanmedian(pred))
    print(e,'truth median medianAbsError invalid',true,med[-1],np.nanmedian(abs(pred-true)),np.isnan(pred).sum())
assert min(np.diff(med))>0
q=clocks(1,6)
print('2 percent efficiency bias and target',length(.98*q[0],q[1])-length(*q),exact(1.1/3)-exact(1/3))
np.savetxt('ruler.dat',np.vstack(raw),fmt='%.12g')
