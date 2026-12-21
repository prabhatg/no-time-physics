"""Exploratory orientation-invariant contrasts from three global Pauli settings."""
from scipy.io import loadmat
from pathlib import Path
import numpy as np,json,sys
from scipy.special import ndtr
if len(sys.argv)>1:
    a=loadmat(sys.argv[1],simplify_cells=True)
    m=a['combtomohistory'].astype(int)
    assert (m[[0,121,242]]==np.array([2,3,5])[:,None]).all()
    np.savetxt('global.txt',a['combdatasorted'][[0,121,242],1:].astype(np.int64),fmt='%d')
shots=np.loadtxt('global.txt',dtype=np.int64)
assert shots.shape==(3,200)
signs=1-2*((shots[:,:,None]>>np.arange(51))%2)
X=signs[:,:,:-1]*signs[:,:,1:]/4
b=np.array(json.load(open('target.json'))['allbond'])
def test(label,w):
    w=(w+w[::-1])/2
    z=X@w
    obs=z.mean(1).sum()
    e=np.linalg.norm(z.std(1,ddof=1))/np.sqrt(200)
    t=b@w
    print(label,'data se target z %.7f %.7f %.7f %.5f'%(obs,e,t,(obs-t)/e))
    return obs,e,t
a,e,t=test('all',np.ones(50))
# exploratory global shrinkage U[0,1] versus ideal. Normal approximation to mean.
se=e/abs(t)
g=a/t
logbf=np.log(np.sqrt(2*np.pi)*se*(ndtr((1-g)/se)-ndtr(-g/se)))+.5*((1-g)/se)**2
print('gain %.7f se %.7f lnZgain/ideal %.6f'%(g,se,logbf))
edge=np.array([1.]*6+[0.]*38+[1.]*6)
test('outer12',edge)
test('middle38',1-edge)
test('outer minus same-gain expectation',edge-(edge@b)/b.sum())
test('dimer shape minus same-gain expectation',b-(b@b)/b.sum())
test('central11',np.array([0.]*17+[1.]*11+[0.]*22))
# e-value, two-sided mixture over betting fractions -1 to 1.
from scipy.special import logsumexp
w=b-b@b/b.sum()
r=(X@w).ravel()/(np.abs(w).sum()/4)
fractions=np.arange(-99,100)/100
E=np.exp(logsumexp(np.log1p(fractions[:,None]*r).sum(axis=1))-np.log(len(fractions)))
print('contrast bound %.8f e-value %.7g reciprocal %.7g'%(np.abs(w).sum()/4,E,1/E))
print('separate axis contrast sums',*[format(x,'.6f') for x in (X@w).mean(1)])
