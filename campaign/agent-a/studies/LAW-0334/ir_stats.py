"""Family-level errors, extrapolation and paired contrasts from ir.dat."""
import numpy as np
from scipy.stats import t
A=np.loadtxt('ir.dat')
assert A.shape==(48,37) and np.isfinite(A).all()
def summary(x,tag):
    print(tag,'mean',*np.atleast_1d(x.mean(0)).round(7),'half95',*np.atleast_1d(x.std(0,ddof=1)*t.ppf(.975,7)/np.sqrt(8)).round(7))
def rates(x,tag):
    summary(x,tag)
    h,k=np.triu_indices(6,1)
    summary(x[:,h]-x[:,k],tag+' pairs')
    print(tag,'unit and gap',max(abs(x.mean(0)-1))<.05,np.ptp(x.mean(0))<.05)
for z in [1,1.4]:
    g=[]
    for L in [2,4,8]:
        a=A[(A[:,1]==L)&(A[:,2]==z)]
        assert np.array_equal(a[:,0],np.arange(8))
        g.append(a[:,18:24])
        tag=f'z{z} L{L}'
        summary(a[:,8:18],tag+' W')
        rates(g[-1],tag+' rates')
        summary(a[:,24:30],tag+' shape residual')
        summary(a[:,30:34],tag+' raw and radius')
        summary(abs(g[-1][:,0]-1),tag+' t absolute error')
    p,q,r=g
    for name,coef in [('1/L',.5),('1/L²',.25),('constant',None)]:
        pred=(p+q)/2 if coef is None else q+coef*(q-p)
        e=(pred-r)**2
        print(z,name,'held-out RMS',np.sqrt(e.mean()),'per probe',*np.sqrt(e.mean(0)).round(6))
    rates(-p/2+q/2+r,f'z{z} linear limit')
    rates(-p/6+q/2+2*r/3,f'z{z} quadratic limit')
    # Additional local cubic diagnostic following Agent B #708.
    a=np.stack([A[(A[:,1]==L)&(A[:,2]==z)] for L in [2,4,8]])
    summary(a[:,:,36].T,f'z{z} local cubic')
    summary(a[:,:,34].T,f'z{z} three-profile consistency')
    for col in [10,11,12,15]:
        W=a[:,:,col]; E=a[:,:,36]
        slope=(W[:2]*E[:2]).sum(0)/(W[:2]**2).sum(0)
        print(z,'column',col+1,'change r',np.corrcoef(W[2]-W[0],E[2]-E[0])[0,1],
              'predictive RMS',np.mean((W[2]*slope-E[2])**2)**.5,
              'constant RMS',np.mean((E[:2].mean(0)-E[2])**2)**.5)
