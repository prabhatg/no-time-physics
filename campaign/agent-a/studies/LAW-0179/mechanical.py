import numpy as np
from scipy.sparse import coo_matrix,eye,kron,bmat,csr_matrix
from scipy.sparse.linalg import expm_multiply
L=8
m=3*L**3
def label(a,p):
    return a*L**3+np.ravel_multi_index(tuple(p%L),(L,L,L))
e=np.eye(3,dtype=int)
col=[]
for i in range(3):
    a,b=(i+1)%3,(i+2)%3
    for r in np.ndindex((L,L,L)):
        p=np.array(r)
        col.extend([label(a,p),label(b,p+e[a]),label(a,p+e[b]),label(b,p)])
R=coo_matrix((np.tile([1.,1.,-1.,-1.],m),(np.arange(4*m),col)),shape=(4*m,m)).tocsr()
B=kron(eye(m),np.roll(np.eye(4),1,axis=1)-np.eye(4),format='csr')
M=2*(B.T@B)
A=R.T@B/4
dev=B-R@A
K=(dev.T@dev)/2
op=bmat([[None,M],[-K,None]],format='csr')
def boundary(x):
    i=4*label(2,np.array([x,0,0]))
    return R[i:i+4].sum(axis=0).A1
p=A.T@boundary(0)
state=np.r_[0*p,p]
data=open('record.log').read().split('L 16')[0].splitlines()
for t in [0,.25,1,2,4,8,12,16,24]:
    q,n=np.split(expm_multiply(t*op,state),2)
    E=A@(M@n)
    def H(q,n):return (n@(M@n)+q@(K@q))/2
    W=H(q,n-p)
    a=next(float(x.split()[3]) for x in data if len(x.split())==6 and x.split()[0]=='%g'%t)
    err=abs(a-W)
    for i in (0,1,3,6,7):
        v=boundary(i)
        y=next(x.split() for x in data if x.startswith('%g %d '%(t,i)))
        err=max(err,abs(v@E-float(y[3])),abs(v@(A@q)-float(y[2])))
    print(t,'energy %.10f after reversal %.10f passed'%(H(q,n),W),err<1e-8)
    assert err<1e-8 and abs(H(q,n)-4.5)<1e-9
