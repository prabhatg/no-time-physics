"""An exact conditional Gaussian sampler for additive marks on the common intervals."""
import numpy as np
from scipy.optimize import brentq
from cones import exact
g=np.random.Generator(np.random.PCG64(349803))
n=131072
def moments(m):
    p=lambda i:sum(m**i)
    return np.sqrt(8)*p(3)/p(2)**1.5,12*p(4)/p(2)**2
def calibrated(k):
    def m(x):return np.array([1]+[x]*(k-1))
    t=brentq(lambda x:moments(m(x))[0]-1.50345,0,1)
    return m(t)
def sample(x):
    # Batch independent draws for uncertainty diagnostics, display 32 batches.
    z=x.reshape(32,-1).mean(1)
    return z.mean(),z.std(ddof=1)/np.sqrt(len(z))
def test(name,x,truth):
    a,b=sample(x)
    print(name,"%.7f %.7f %.7f %.4f"%(truth,a,b,(a-truth)/b),bool(abs(a-truth)<5*b))
def corr(a):
    m=exact(a)
    K=np.diag(m[:3]);K[np.triu_indices(3,1)]=m[3:]
    K=K+np.triu(K,1).T
    return K/np.sqrt(np.outer(m[:3],m[:3]))
for a in [0,-.2]:
    K=corr(a);tri=K[0,1]*K[0,2]*K[1,2]
    print("root",a,"overlaps",*("%.8f"%q for q in K[np.triu_indices(3,1)]))
    # Same input for all rivals at this preparation. Different preparations here
    # are separate Monte Carlo score sets. cones.py uses identical events for both.
    z=g.normal(size=(n,6,3))@np.linalg.cholesky(K).T
    for name,m in [('one',np.ones(1)),('three',np.ones(3)),('fit4',calibrated(4)),('fit6',calibrated(6))]:
        v=(m[None,:,None]*(z[:,:len(m),:]**2-1)).sum(axis=1)/np.linalg.norm(m)/np.sqrt(2)
        skew,k4=moments(m)
        print(name,"lastWeight %.8f skew %.8f k4 %.8f"%(m[-1],skew,k4))
        for i,j in [(0,1),(0,2),(1,2)]:
            test(str(i)+str(j),v[:,i]*v[:,j],K[i,j]**2)
        test("triple",v.prod(1),skew*tri)
        test("connected4",v[:,0]**4-3,k4)
    z0=g.normal(size=(n,3))@np.linalg.cholesky(K*K).T
    test("matchedGaussian01",z0[:,0]*z0[:,1],K[0,1]**2)
    test("matchedGaussian012",z0.prod(1),0)
    print("predicted I closure %.8f"%(1.50345*tri))
