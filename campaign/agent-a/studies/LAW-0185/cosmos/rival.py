from analysis import *
from scipy.optimize import brentq
# Causal four-volume of a flat power-law spacetime extending to a=0.
def cone(q):
    return 8*np.pi/((q+3)*(2*q+2)*(3*q+1)*4*q)
for q in [.4725,1,1.5]:
    def integrand(a):
        r=-np.log(a) if q==1 else (1-a**(q-1))/(q-1)
        return (4*np.pi/3)*a**(q+2)*r**3
    value=quad(integrand,0,1,epsabs=1e-11)[0]
    assert abs(value-cone(q))<1e-9
    print(fmt('q H4V B for exchange',q,value,(3-2*q)*np.sqrt(value)))
from randomwalk import B
for b in [B,A]:
    q=brentq(lambda q:(3-2*q)*np.sqrt(cone(q))-b,.01,1.5)
    print(fmt('B q score exchange',b,q,test(power,q)))
# Same rms and zero mean on a specified, nonrandom sequence of cone volumes.
U=np.array([1,-1])[:,None]
Z=np.array([0,0,np.sqrt(2),-np.sqrt(2)])[None,:]
for t in [1/100,1/4,1/2,1]:
    X=np.sqrt(t)*U+np.sqrt(1-t)*Z
    assert abs(X.mean())<1e-12 and abs((X*X).mean()-1)<1e-12
    assert np.allclose(X[0,:2]/np.sqrt(t),1)
    print(fmt('V/V0 constant branch rms corr_today Brownian',t,X[0,0]/np.sqrt(t),np.sqrt((X*X).mean()),(X*U).mean(),np.sqrt(t)))
for t,s in [(.01,.25),(.25,.5),(.5,1)]:
    print(fmt('earlier later correlation rival Brownian',t,s,np.sqrt(t*s)+np.sqrt((1-t)*(1-s)),np.sqrt(t/s)))
# Independent auxiliary variables on an ordinary Euclidean order.
r=np.arange(1,17)
R=np.array([[(i<=j) for i in r] for j in r],float)
cov=R@R.T/np.outer(r,r)
assert np.allclose(cov,1/np.maximum.outer(r,r))
print(fmt('Euclidean iid averages, rms',*np.sqrt(cov.diagonal()[[0,3,8,15]])))
