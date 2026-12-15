import numpy as np
from model import cases
from shared import get
from math import comb
from scipy.optimize import linprog
from scipy.linalg import solve_triangular

def setup(d,n,row,idx):
    _,R=get(d,n,0)
    k=(1.*R@R).astype(int)
    e=.03
    tab=[e*sum(float(a)*comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(row) if i<=j) for j in range(k.max()+1)]
    B=R*np.array(tab)[k]-np.eye(n)
    G=solve_triangular(B,np.eye(n))
    P=(G-G.T)[:,idx]
    Y=G.T@P
    active=((R.T+1.*np.eye(n))@(R|R.T)[:,idx]).any(1)
    return P,Y[active]
def form(X):
    i,j=np.triu_indices(X.shape[1])
    return X[:,i]*X[:,j]
if __name__=='__main__':
    for args,idx in zip(cases(),open('columns'),strict=True):
        d,n,name,row=args
        P,Y=setup(d,n,row,list(map(int,idx.split())))
        a=form(P).sum(0)
        nn=np.linalg.norm(Y,axis=1)
        assert min(nn)>1e-14
        b=form(Y/nn[:,None])
        s=linprog(a,A_ub=-b,b_ub=np.zeros(len(b)),bounds=(-1,1))
        assert s.success
        if s.fun<-0.001:
            z=s.x+0.0001*(np.triu_indices(20)[0]==np.triu_indices(20)[1])
            print(d,n,name,"no",*np.rint(z*10**7).astype(int),flush=True)
        else:
            m=len(Y)
            T=np.vstack([-np.eye(m),np.ones((1,m))]).T
            q=linprog(np.r_[np.zeros(m),-1],A_eq=np.vstack([b,np.zeros(210)]).T,b_eq=a,A_ub=T,b_ub=np.zeros(m))
            assert q.success and q.fun<-0.0001
            from scipy.linalg import qr
            idx=qr(form(Y).T,pivoting=True,mode="economic")[2][:210]
            print(d,n,name,"yes",*np.rint(q.x[:-1]*10**10/nn**2).astype(int),*idx,flush=True)
