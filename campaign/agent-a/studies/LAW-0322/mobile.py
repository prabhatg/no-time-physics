"""A heavy particle on the even sublattice and a heavy hole on the odd one."""
from ensemble import *
from scipy.optimize import brentq
from scipy.linalg import block_diag
labels=list(product([0,2],[1,3]))
def heavy(w,m,sign):
    a=np.sqrt(w);r=np.r_[a[0],(a[1:]+a[:-1])/2,a[-1]]
    blocks=[]
    for p,h in labels:
        charge=np.eye(4)[p]-np.eye(4)[h]
        F=np.cumsum(charge)[:-1]*sign
        assert np.array_equal(np.diff(F,prepend=0,append=0),sign*charge)
        blocks.append(chain(w,F)+np.eye(6)*m*(r[p]+r[h]))
    K=np.zeros((4,4))
    for i,(p,h) in enumerate(labels):
        for j,(x,y) in enumerate(labels):
            if i<=j or (x!=p and y!=h):continue
            l,u=sorted((p,x) if p!=x else (h,y))
            t=(r[l]+r[u])/(4*m*sum(a[l:u])**2)
            K[i,i]+=t;K[j,j]+=t;K[i,j]=K[j,i]=-t
    return block_diag(*blocks)+np.kron(K,np.eye(6))
def echo(g,n,p):
    x=g/n
    return [(1+4*(1-p)*np.sin(x/2)**2/p**2)**-12,(1+(x/p)**2)**-12]
def cov(p,x,f):return p@((x-p@x)*(f-p@f))
def score(n,w,m,s):
    old=np.kron(np.eye(4),chain(w));H=heavy(w,m,s)
    E,V,r,z=eig(H);E0,U,p,z0=eig(old)
    D=switch(old,H);assert abs(z-z0-D[0])<1e-9
    # A second apparatus has equal populations on two distinct input shells.
    work=E[:,None]-E0;T=(V.T@U)**2
    assert (work.max()<96 and work.min()>-96)
    for B in (96,160):
        bill=B-(B+E0-E[:,None])
        assert abs((p*T*bill).sum()-D[1])<1e-9 and abs(np.log((p*T*np.exp(-2*bill)).sum())-D[0])<1e-9
    R=(V**2@r).reshape(4,6)
    odd=(R.sum(0)@(links(4)[-1][:,1]%2))
    sourceCenter=R[labels.index((2,1))].sum()
    entropy=lambda p:-p@np.log(p)
    t=E[1]-E[0];g=E[2]-E[0]
    return [*D,(E[0]-E0[0])/2,entropy(r)-entropy(p),odd,sourceCenter,t,g/t,
            *echo(t,n.sum(),1),*echo(t,n.sum(),.5),*echo(g,n.sum(),1),*echo(g,n.sum(),.5),
            (r@(E-E[0]))-(p@(E0-E0[0]))]
def conditional(p,z):
    return np.array([logsumexp(np.log(p[counts[:,1]==k])+z[counts[:,1]==k])-np.log(sum(p[counts[:,1]==k])) for k in range(3,8)])
def main():
    Y=counts[:,1];rows=[]
    for m in (1,2,4):
        proxy=softmax(np.log(P0)-2*(.47117+m/2)*W[:,1])
        results=[]
        for s in (-1,1):
            A=np.array([score(n,w,m,s) for n,w in zip(counts,W)])
            z=A[:,0];p=softmax(np.log(P0)+z)
            f=-.5*conditional(P0,z)
            covar=cov(P0,Y,z)
            tilt=lambda t:softmax(np.log(P0)+t*z)@Y
            assert abs((tilt(1e-5)-tilt(-1e-5))/2e-5-covar)<1e-8
            assert abs(cov(P0,Y,np.exp(z))/(P0@np.exp(z))-(p-P0)@Y)<1e-9
            results.append(p)
            entropy=lambda p:-p@np.log(p)
            print('M sign',m,s,'dcount firstorder work conditionalF',fmt([(p-P0)@Y,covar,P0@A[:,1],*f]))
            print('dressed pair half SEdisp entropy odd center gap ratio echoes visible excess',fmt([*describe(A[:,5],p),*(p@A[:,6:])]))
            print('order entropy change ground-density addition',fmt([entropy(p)-entropy(P0),p@(2*A[:,5]/np.sqrt(W).sum(1))]))
            for n,pr,t in zip(counts,p,A):rows.append([*n,m,s,pr,*t])
        p=np.mean(results,axis=0)
        print('mass proxy actual mean-abs-forecast-difference',m,fmt([(proxy-P0)@Y,(p-P0)@Y,abs((proxy-p)@Y)]))
    save('mobile.dat',rows)
    # Recreate B single U(1) thermal case, then include both copies and singlets
    a0=np.array([eig(chain(w))[3] for w in W])
    zz=np.array([[eig(chain(w,[0,q,0]))[3] for w in W] for q in [-1,1]])-a0
    for p in (softmax(prior+a0),P0):
        shift=lambda c:(np.mean(softmax(np.log(p)+zz-2*c*W[:,1],axis=1),axis=0)-p)@Y
        print('fixed test shift first-order root',fmt([shift(0),cov(p,Y,zz.mean(0)),brentq(shift,-1,1)]))
if __name__=='__main__':main()
