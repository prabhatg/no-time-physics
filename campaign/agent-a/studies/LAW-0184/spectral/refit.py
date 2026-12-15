"""Post-score feasibility. Rank-one spectral atoms, no implicit pole fit."""
from score import *
from scipy.optimize import linprog
def solve(i,X,extra):
    w=softmax(X[:,2])
    Y=X[:,3:81].reshape(len(X),2,13,3)[:,i]@D.T
    def full(g):
        return np.r_[obs(g),cand@g[:,0],old@g[:,0]]
    A=np.stack([full(g) for g in Y])
    m=w@A;s=se(A,w)
    if extra:
        W=np.loadtxt(Path(sys.argv[2])/'long/rows')
        q=softmax(W[:,2]);g=W[:,3:].reshape(len(W),2,19,3)[:,i]@D.T
        b=np.loadtxt('bounds36.txt')
        def ex(y):
            return np.r_[y.reshape(-1),y[0,0]-2.5*y[1,0],y[2,4]-y[18,4],b@y[:13,0]]
        extraY=np.stack([ex(y) for y in g])
        M=Y0[:,1+7*i:8+7*i]
        m=np.r_[m,q@extraY,v@M];s=np.r_[s,se(extraY,q),se(M,v)]
    E=-np.log([.462,.335,.271])
    a=np.sqrt(E[i+1]**2-E[0]**2)
    for low in [a,1.24*a,2*np.arcsinh(np.sqrt(1+i)/2)]:
        E,x,y=np.array([(e,u,v) for e in [low,*[k for k in np.arange(.6,2.251,.01) if k>low+.002],2.5,3.,3.5,4.,4.71239,6.,8.,10.]
            for u,v in [(0.,1.),(1.,0.),*[(1.,t) for t in [.25,.5,.68,.72,.76,.77,.78,.79,.80,.81,.82,.83,.84,.85,.86,.87,.88,.9,1.,1.2]]]]).T
        f=np.cosh(np.outer(E,12-np.arange(13)))/np.cosh(12*E[:,None])
        z=np.stack([x*x,x*y,y*y],axis=1)@D.T
        P=np.stack([full(uu[:,None]*vv) for uu,vv in zip(f,z)]).T
        if extra:
            R36=np.cosh(np.outer(E,18-np.arange(19)))/np.sinh(18*E[:,None])*np.tanh(12*E[:,None])
            R12=np.cosh(np.outer(E,6-np.arange(7)))/np.sinh(6*E[:,None])*np.tanh(12*E[:,None])
            P=np.vstack([P,np.stack([ex(uu[:,None]*vv) for uu,vv in zip(R36,z)]).T,(R12*x[:,None]**2).T])
        L=np.vstack([P/s[:,None],-P/s[:,None]])
        h=np.r_[m/s,-m/s]
        top=(E==low)*P[0];c=.1*P[0]-top
        sol=linprog(np.r_[np.zeros(len(E)),1],np.vstack([np.c_[L,-np.ones(len(h))],np.r_[c,0]]),np.r_[h,0])
        assert sol.success
        r=sol.x[:-1].clip(min=0)
        assert abs(c@r)<1e-6 or c@r<0
        err=max(abs(P@r-m)/s)
        assert abs(err-sol.fun)<1e-4
        R=r*x*x*np.tanh(12*E)
        say('star',i,int(extra),low,'fit',err,'fraction',top@r/(P[0]@r),'impulse',2*R@np.sin(E),'filter',R@((E*np.cos(E)+np.sin(E)/2)/(E*E+.25)))
        for j in np.where(r>1e-10)[0]:
            print('atom %.15g %.6g %.6g %.15g'%(E[j],x[j],y[j],r[j]))
if __name__=='__main__':
    X=np.loadtxt(Path(sys.argv[2])/'rows')
    Y0=Y
    for extra in [False,True]:
        for i in [0,1]:solve(i,X,extra)
