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
    return X,r,T,rows
def norm(X):return sum(int(x)**2 for x in np.ravel(X))
def dual(n,k,cert):
    X,r,T,rows=history(n,k)
    (b,d,c)=cert
    B,H=np.array(b,object)
    D,J=np.array(d,object)
    assert B.shape==(2*len(rows),D.shape[0]) and D.shape[1]==2*n and len(c)==len(rows)
    assert np.shape(c)==(len(rows),2,4,5) and B.shape==H.shape and D.shape==J.shape
    assert norm(b)*norm(d)<2**124 # Cauchy, absolute partial sums below 2^62
    B,H,D,J=map(lambda z:z.astype(np.int64),(B,H,D,J))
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
from paths import S,table,times
import gzip,struct,subprocess
from math import lcm
P=10**11
def primal(n,k,T,rows,tab,bound,only=False):
    raw=np.frombuffer(gzip.open(f'cert/row{n}_{k}.bin.gz').read(),dtype='<i4').tolist()
    m=len(rows)*2
    blocks=np.zeros((2,2,m,2*n),dtype=np.int64)
    cur=0
    for b,(j,a,M) in enumerate(rows):
        piv=raw[cur:cur+5];cur+=5
        assert len(set(piv))==5 and min(piv)>=0 and max(piv)<len(a)
        rest=[i for i in range(len(a)) if i not in piv]
        values=[]
        for F in T:
            A=np.zeros((4,len(a)),object)
            size=len(rest)*4
            A[:,rest]=np.array(raw[cur:cur+size],object).reshape(4,-1);cur+=size
            rhs=10**8*F-A@M
            sol=fmpz_mat(M[piv].T.tolist()).solve(fmpz_mat(rhs.T.tolist()))
            d=lcm(*(int(x.denominator) for x in sol.entries()))
            A*=d
            for i,q in enumerate(piv):
                for t in range(4):A[t,q]=int((sol[i,t]*d).numerator)
            d*=10**8
            assert np.array_equal(A@M,F*d)
            values.append((d,A.tolist()))
        (d,A),(e,B)=values
        for t,i in enumerate(a):
            for s in range(4):
                x=A[s][t]*e;y=B[s][t]*d
                for f,phase in enumerate([(S,S,0,0),tab[i,j]]):
                    box=times((x,x,y,y),phase)
                    for c,(lo,hi) in enumerate(zip(box[::2],box[1::2])):
                        z=lo*P//(d*e*S)
                        assert abs(z)<=P and hi*P<=(z+2)*d*e*S
                        blocks[f,c,2*b+s//2,2*i+s%2]=z
    assert cur==len(raw) and 8*m*2*n*10**14 < P**2 # complex Frobenius rounding < 10^-7
    for f,(u,v) in enumerate(blocks):
        if only and f==0:continue
        A,B=fmpz_mat(u.tolist()),fmpz_mat(v.tolist())
        C=-(A*A.transpose()+B*B.transpose())
        D=A*B.transpose()-B*A.transpose()
        for i in range(m):C[i,i]+=(bound*(P//10**5)-P//10**7)**2
        H=np.block([[np.array(Z.tolist(),object) for Z in row] for row in ((C,-D),(D,C))])
        assert np.array_equal(H,H.T)
        # Multiply by 10^12 and floor. Subtract dimension to bound rounding.
        w=np.asarray([int(q)//(P**2//10**12) for q in H.ravel()],dtype=np.int64).reshape(2*m,2*m)
        w[np.diag_indices(2*m)]-=2*m
        assert subprocess.check_output([sys.argv[1]],input=struct.pack('i',2*m)+w.tobytes())==b'positive\n'
        print('primal',n,k,'active',len(rows),'field',f,'bound x100000',bound,'pivots',2*m,flush=True)
def dualread(n,k,prefix):
    g,h,c=json.load(gzip.open(f'cert/{prefix}{n}_{k}.json.gz'))
    assert g==n and h==k
    def integer(x):return type(x)is int or type(x)is list and all(map(integer,x))
    assert integer(c)
    return c
if __name__=='__main__':
    for n,k,z in [(128,24,94300),(256,30,96300),(256,32,93800),(512,49,99950),(512,64,93500),(1024,68,99960),(1024,128,92900)]:
        X,r,T,rows=history(n,k)
        tab=table(X,r,rows)
        primal(n,k,T,rows,tab,z)
        if k in (24,30,49,68):dual(n,k-1,dualread(n,k-1,'dual'))
    for n,k,z in [(512,47,99995),(1024,66,99990)]:
        X,r,T,rows=history(n,k)
        primal(n,k,T,rows,table(X,r,rows),z,True)
