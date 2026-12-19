from rays import *
from scipy.optimize import brentq
p=np.r_[four,2.4]
a=echo(.12,p)[1];b=echo(.12,p,.2)[1]
def c(x):return cr(x[:4])
def d(x):return cr(x[[0,1,2,4]])
def tilt(x,q):return np.arctan2(q*np.sin(x),np.cos(x))
print('bias detector-only and both clocks',c(tilt(a,1.02))-c(p),c(tilt(a,1.02))-c(tilt(p,1.02)))
print('true fifth rival',d(a)-d(p),d(b)-d(p))
q=brentq(lambda r:c(tilt(a,r))-c(b),.9,1.1)
print('gain copying rival fitted residual, fifth difference',q,c(tilt(a,q))-c(b),d(tilt(a,q))-d(b))
assert abs(c(tilt(a,q))-c(b))<1e-10
# retain signs, swap physical X and Y channels then unpermute, average raw components
x=np.cos(a);y=np.sin(a)
meas=np.arctan2((1+q)*y,(1+q)*x)
print('swapped residual',c(meas)-c(p))
assert abs(c(meas)-c(p))<1e-10
shift=a.copy();shift[3]+=.001
print('delay residual',c(shift)-c(p))
