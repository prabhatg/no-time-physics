"""No optimizer import. Validate exact certificates on the regenerated history."""
import sys,json
from shared import get
import numpy as np
from flint import fmpz_mat
from math import lcm
Q=10**7
def history(n,k):
    p,r=get(4,n,0)
    X=np.rint(p*Q).astype('int64')
    h=round((2*np.pi/(3*n))**.25*Q)
    assert np.max(abs(X))<3*Q
    dt=X[None,:,0]-X[:,None,0]
    assert np.array_equal(r,(dt>0)&(dt**2>sum((u-u[:,None])**2 for u in X.T[1:])))
    T=[np.array([[-Q,h,0,0,h],[0,0,h,0,0],[0,0,h,0,0],[-Q,h,0,0,-h]],object),
       np.array([[0]*5,[0,0,0,-h,0],[0,0,0,h,0],[0]*5],object)]
    rows=[]
    for j in range(n):
        a=np.nonzero(r[:,j])[0]
        if len(a)>=k:
            M=np.column_stack((np.full(len(a),Q),X[a]-X[j])).astype(object)
            rows.append((j,a,M))
    return T,rows
def norm(X):return sum(int(x)**2 for x in np.ravel(X))
def dual(n,k,cert):
    T,rows=history(n,k)
    (b,d,c)=cert
    B,H=np.array(b,object)
    D,J=np.array(d,object)
    assert B.shape==(2*len(rows),D.shape[0]) and D.shape[1]==2*n and len(c)==len(rows)
    assert np.shape(c)==(len(rows),2,4,5) and B.shape==H.shape and D.shape==J.shape
    val=err=0
    for i,(_,a,M) in enumerate(rows):
        e=(a[:,None]*2+np.arange(2)).ravel()
        U,V=B[2*i:2*i+2],H[2*i:2*i+2]
        W,Z=D[:,e],J[:,e]
        for R,C,F in zip((U@W-V@Z,U@Z+V@W),np.array(c[i],object),T):
            assert C.shape==(4,5)
            val+=sum((C*F).ravel())
            err+=norm(C@M.T-R.reshape(2,-1,2).transpose(0,2,1).reshape(4,-1))
    free=2*val-norm(b)-norm(d)
    print('dual',n,k,len(rows),'gap x2 %.8f residual cost x2 %.8f'%(free/1e18,2*(2*len(rows)*err)**.5/1e18),flush=True)
    assert free>0 and free*free>8*len(rows)*err
def primal(n,k,cert):
    T,rows=history(n,k)
    assert len(cert)==len(rows)>0
    m=2*len(rows)
    D=[]
    Z=np.zeros((2,m,2*n),object)
    for i,((j,a,M),(u,v,fields)) in enumerate(zip(rows,cert)):
        assert u==j and v==a.tolist() and len(fields)==2
        q=lcm(*[d for d,A in fields])
        D.extend([q,q])
        for B,(d,A),F in zip(Z,fields,T):
            A=np.asarray(A,object)
            assert d>0 and A.shape==(4,len(a)) and np.array_equal(A@M,d*F)
            B[2*i:2*i+2,(2*a[:,None]+np.arange(2)).ravel()]=A.reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)*(q//d)
    X,Y=[fmpz_mat(z.tolist()) for z in Z]
    A=-(X*X.transpose()+Y*Y.transpose())
    B=X*Y.transpose()-Y*X.transpose()
    for i,d in enumerate(D): A[i,i]+=d*d
    H=np.block([[np.array(C.tolist(),object) for C in row] for row in ((A,-B),(B,A))])
    D=D+D
    assert np.array_equal(H,H.T)
    if n>256:
        from factors import factor
        factor(H,D)
        scale=10**9
        for i,x in enumerate(D):
            for j,y in enumerate(D):
                H[i,j]=int(H[i,j])*scale//(x*y)-int(i==j)*len(D)
        # Rational lower Schur bounds. Entry flooring loses <1 per entry.
        assert max(abs(int(z)) for z in H.ravel())<2**31
        W=np.array(H,dtype=np.int64)
        while len(W):
            assert W[0,0]>0 and W.max()<2**31 and W.min()>-2**31
            v=W[1:,0]
            W=W[1:,1:]+(-np.outer(v,v))//W[0,0]
            W[np.diag_indices(len(W))]-=len(W)
        print('primal',n,k,len(rows),'pivots',len(D),'LDL circuit + lower enclosure',flush=True)
        return
    G=fmpz_mat(H.tolist())
    P,L,S,U=G.fflu()
    assert P.is_diagonal() and L==U.transpose() and all(S[i,i]>0 and L[i,i]>0 for i in range(len(D)))
    assert S.is_diagonal()
    print('primal',n,k,len(rows),'pivots',len(D),'direct' if n<=256 else 'LDL circuit + lower enclosure',flush=True)
if __name__=='__main__':
    for path in sys.argv[1:]:
        n,k,c=json.load(open(path))
        def integers(x):
            return type(x) is int or (type(x) is list and all(map(integers,x)))
        assert integers([n,k,c]) and n in [128,256,512,1024] and 0<k<n
        (dual if 'dual' in path.split('/')[-1] else primal)(n,k,c)
