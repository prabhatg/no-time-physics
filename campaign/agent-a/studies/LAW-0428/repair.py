"""One local autonomous rule, a parallel control, and a deliberately nonlocal bypass."""
import numpy as np
from math import sqrt,pi,comb,exp
from scipy.linalg import expm
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom
from exposure import arrays,phi
def match(x,y):
    assert np.allclose(x,y,atol=2e-11,rtol=0)
def prefix(n,delta):
    # Build every allowed local edge of the full configuration graph.
    x,f,d=arrays(n)
    s=np.arange(len(x))
    h=diags(delta*(d+2*x[:,-1]),format='csr')
    for j in range(1,n):
        ctrl=x[:,j-1]*(1-x[:,j+1] if j<n-1 else x[:,0])
        rows=s[ctrl==1]
        h+=csr_matrix((np.full(len(rows),2*sqrt(j*(n-j))/n),(rows,rows^(1<<j))),shape=h.shape)
    nodes=2**np.arange(1,n+1)-1
    assert h[:,nodes].nnz==h[nodes,:][:,nodes].nnz
    assert h[:,0].nnz==0 or np.max(abs(h[:,0].data))==0
    assert (h-h.T).nnz==0
    return h[nodes,:][:,nodes].toarray(),x[nodes],d[nodes]
def run(n):
    delta=.3
    h,x,d=prefix(n,delta)
    t=pi*n/4
    z=np.eye(n)[0]
    rates=1+np.roll(x,1,axis=1)-x
    match(((rates-1)**2).sum(axis=1),d)
    match(rates.sum(axis=1),n)
    for r in np.linspace(0,1,41):
        p=abs(expm(-1j*t*r*h)@z)**2
        match(p,binom.pmf(np.arange(n),n-1,np.sin(pi*r/2)**2))
        match(delta*p@d+2*delta*p[-1],2*delta)
        if r==.5:
            print('midpoint N',n,'defect mean %.10f'%(p@d))
            print('clock curvature ratios',' '.join('%.8f'%j for j in p@rates))
            match(p@rates,np.r_[p[-1],1+p[:-1]])
    I=2*t*(1-comb(2*n-2,n-1)/4**(n-1))
    assert I>=n/(2*phi)
    print('T %.9f exposure %.9f'%(t,I))
    # Correct loss term uses D, not the compensation energy.
    for k in [.2,1.]:
        final=expm(t*(-1j*h-.5*k*np.diag(d)))@z
        print('kappa %.2f no alarm %.10g joint %.10g'%(k,np.vdot(final,final).real,abs(final[-1])**2))
        if n==12 and k==1:assert abs(final[-1])**2<.018264
def parallel(n):
    x,f,d=arrays(n)
    rows=np.repeat(np.arange(2**n),n-1)
    cols=rows^np.tile(1<<np.arange(1,n),2**n)
    h=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(2**n,2**n))
    initial=np.zeros(2**n)
    initial[1]=1
    for k in [0.,1.]:
        a=expm_multiply((-1j*h-k*.5*diags(d,dtype=float))*pi/2,initial)
        j=abs(a[-1])**2
        print('parallel N %d kappa %.2f joint %.10g'%(n,k,j))
        if not k: match(j,1)
        else: assert j<.018264
    print('parallel exposure %.9f'%(pi/2+(n-2)*pi/8))
    bypass=np.array([[-1,-1j],[-1j,0]])
    print('correlated bypass joint %.10f'%abs(expm(pi/2*bypass)[1,0])**2)
for n in (6,12):run(n)
parallel(12)
