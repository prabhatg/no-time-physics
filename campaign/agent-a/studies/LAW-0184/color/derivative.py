import numpy as np
from controls import fmt
from pathlib import Path
cold,hot=map(np.loadtxt,['cold.dat','hot.dat'])
X=np.hstack([np.vstack([cold,hot]),np.loadtxt('sources.dat')])
assert np.max(abs(X[:,-2:].sum(1)-1536*X[:,4]))<1e-9
def grad(A,st):
    Z=A[:,-2:]@np.array(st)
    w=np.exp(A[:,11])
    C=A[:,12:24].reshape(len(A),4,3)
    def energy(h):
        b=w*np.exp(h*Z)
        mu=np.einsum('i,ijk->jk',b,C)
        return np.arccosh(mu[:,1]/mu[:,2])
    d=np.einsum('i,ijk->jk',w*Z,C)/np.einsum('i,ijk->jk',w,C)
    E=energy(0)
    g=(d[:,1]-d[:,2])/np.tanh(E)
    h=1.e-5
    assert abs(g-(energy(h)-energy(-h))/(2*h)).max()<1e-7
    return np.r_[g,g[1:]-g[0]]
for s in [[1,0],[0,1],[1,1],[1,-1]]:
    print(s,'dE[0:4] d(Ej-E0)[1:4]',fmt(grad(X,s)))
    for n in [2,4,8]:
        loo=np.array([grad(np.delete(X,slice(i,i+n),axis=0),s) for i in range(0,48,n)])
        print('err',n,fmt(np.sqrt(len(loo)-1)*loo.std(0)))
