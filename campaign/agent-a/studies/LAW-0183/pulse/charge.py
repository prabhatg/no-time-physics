from pathlib import Path
from scipy.optimize import linprog
import numpy as np,sys
A=np.loadtxt('../trace/anchors.dat')
B=np.loadtxt(Path(sys.argv[1])/'rows')
def weights(x):
    u=np.exp(x-x.max());return u/u.sum()
sets=[(np.loadtxt('charge12.dat').reshape(256,2,3,6),weights(A[:,0])),
      (B[:,81:].reshape(256,2,3,12),weights(B[:,2]))]
def estimates(y,w):
    def err(n):
        z=w[:,None]*y
        jk=(z.sum(0)-z.reshape(-1,n,y.shape[1]).sum(1))/(1-w.reshape(-1,n).sum(1)[:,None])
        return jk.std(0)*np.sqrt(len(jk)-1)
    return w@y,np.maximum(err(16),err(32))
for i,x0 in enumerate([.462,.335,.271]):
    for common in [True,False]:
        zz=[]
        for y,w in sets:
            T=y.shape[-1]
            P=np.eye(T)
            if i==1:
                # target cosh^2 combination around the midpoint
                P=np.vstack([P,np.r_[np.zeros(T-3),.5,-10/3,59/18]])
            q=y[:,:,i,:]@P.T
            z=np.column_stack([q[:,0],q[:,1],q.mean(1)])
            m,s=estimates(z,w)
            if T==12 and common:
                t=y[:,:,i,:].mean(1)
                r=y.mean(1)
                def energy(a,b):return np.arccosh((a+b)/2)
                print('star',i,'cosh effective E at centers 2 to 5',
                 *('%.8g'%e for e in energy((w@t[:,:4])/(w@t[:,1:5]),(w@t[:,2:6])/(w@t[:,1:5]))))
            u=np.arange(40,round(x0*1000)+1)/1000
            t=np.arange(1,T+1)[:,None]
            K=(u**t+u**(2*T-t))/(u+u**(2*T-1))
            if common:K*=((1+u**12)/(u+u**11)*(u+u**(2*T-1))/(1+u**(2*T)))
            Z=np.tile(P@K,(3,1))
            zz.append((Z/s[:,None],m/s))
        for tag,(z,b) in ([('both',(np.vstack([k for k,m in zz]),np.hstack([m for k,m in zz])))] if common else zip(['12','24'],zz)):
            # ≥10 percent of total coefficient on the slow component
            L=np.vstack([z,-z])
            C=np.vstack([np.column_stack((L,-np.ones(len(L)))),np.r_[np.full(len(u)-1,.1),-.9,0]])
            sol=linprog(np.r_[np.zeros(len(u)),1],C,np.r_[b,-b,0],method='highs')
            assert sol.success
            print(i,tag,'minimax %.7g'%sol.fun,'(x,coefficient)',*['%.6g/%.10g'%(x,y) for x,y in zip(u,sol.x[:-1]) if y>1e-10])
