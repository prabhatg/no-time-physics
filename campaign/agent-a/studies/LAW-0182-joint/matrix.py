from scipy.optimize import linprog
import numpy as np
from pathlib import Path
import sys
base=Path(sys.argv[1])
X=np.vstack([np.loadtxt(base/(name+'.fields')) for name in ['2601','2611']])
w=np.exp(X[:,2]-X[:,2].max())
M=np.loadtxt(base/'moments')
p=np.array([[1,0,0],[0,1,0],[0,0,1],[-.82,1,0],[.82**2,-1.64,1]])
def transform(A):
    return (A.reshape(-1,7,3)@p.T).reshape(-1,35)
def stats(x,n):
    z=x*w[:,None]
    y=(z.sum(0)-z.reshape(-1,n,x.shape[1]).sum(1))/(w.sum()-w.reshape(-1,n).sum(1))[:,None]
    return y.std(0)*np.sqrt(len(y)-1)
t=np.arange(7)
image=lambda a:np.cosh((6-t)*a)/np.cosh(6*a)
E=-np.log([.462,.335,.271])
for i in [0,1]:
    records=M[:,21*i:21*(i+1)]
    mu=w@records/w.sum()
    target=transform(mu)[0]
    sd=np.minimum(*[stats(transform(records),n) for n in [16,32]])
    for scale in [1.,1.24]:
        low=scale*np.sqrt(E[i+1]**2-E[0]**2)
        high=max(low,[.94,1.35][i])
        init=np.outer(.10*image(low)+.90*image(high),mu[:3])
        old=abs(transform(init)[0]-target)/sd
        print('shell',i,'scale',scale,'old raw projected %.4f %.4f'%(old.reshape(-1,5)[:,:3].max(),old.max()))
        states=[];basis=[]
        for energy in [low,*[u for u in np.arange(.8,2.501,.02) if u>low+.001],3.,4.,6.,10.]:
            for a,b in [(1,0),(0,1),*[(1,v) for v in [.4,.65,.76,.78,.79,.80,.81,.82,.83,.84,.85,.86,.88,.93,1.2]]]:
                states.append((energy,a,b))
                basis.append(np.outer(image(energy),[a*a,a*b,b*b]))
        A=transform(np.array(basis)).T
        c=np.array([int(u[0]==low) for u in states])
        Z=np.block([[A/sd[:,None],-np.ones((35,1))],[-A/sd[:,None],-np.ones((35,1))]])
        # low weight must reach 10% both of central measured and predicted C11(0)
        C=np.vstack([np.r_[-c*A[0],0],np.r_[(.1-c)*A[0],0]])
        res=linprog(np.r_[np.zeros(len(c)),1.],A_ub=np.vstack([Z,C]),b_ub=np.r_[target/sd,-target/sd,-.1*target[0],0],method='highs')
        assert res.success
        weights=res.x[:-1]
        r=A@weights
        print('new max standardized error %.6f threshold fraction %.6f'%(max(abs(r-target)/sd),((c*A[0])@weights)/r[0]))
        assert np.all(weights>=-1e-10)
        for k in np.where(weights>1e-11)[0]:
            print('E a b weight %.12g %.6g %.6g %.12g'%(*states[k],weights[k]))
