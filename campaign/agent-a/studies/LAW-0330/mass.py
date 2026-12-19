"""Two-site, charge-block, equal two-state density matrix truncation."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
rng=np.random.default_rng(32806)
def run(n,keep):
    h=np.sqrt(2)/n
    t=-.5/h
    one=(np.zeros((1,1)),np.zeros((1,1)),np.array([0]))
    L={0:one};R={n:one}
    S=np.array([[0.,1.],[0.,0.]])
    def V(i,q): # link immediately after site i-1
        return h/2*(q-i//2-.25*(-1.)**(i-1))**2
    def grow(B,i,left):
        H,A,q=B
        C=np.kron(A,S.T)
        H=np.kron(H,np.eye(2))+t*(C+C.T)
        # internalized old edge
        if 0<i<n:
            H+=np.diag(np.repeat(V(i,q if left else n//2-q),2))
        return H,np.kron(np.eye(len(q)),S),np.repeat(q,2)+np.tile([0,1],len(q))
    for i in reversed(range(n)):
        R[i]=np.zeros((1,1)),np.zeros((1,1)),np.array([(n-i+1)//2])
    def step(i,left):
        H,A,q=grow(L[i],i,True);K,B,r=grow(R[i+2],i+2,False)
        l,j=np.where(q[:,None]+r==n//2)
        H=H+np.diag(V(i+1,q))
        def mv(v):
            x=np.zeros((len(q),len(r)));x[l,j]=v
            return (H@x+x@K+t*(A@x@B+A.T@x@B.T))[l,j]
        d=len(l)
        if d<=5:
            E,W=np.linalg.eigh(np.stack([mv(z) for z in np.eye(d)]))
        else:
            E,W=eigsh(LinearOperator((d,d),matvec=mv,dtype=float),k=2,which='SA',tol=2e-12,v0=rng.normal(size=d))
        M=np.zeros((len(q),len(r),2));M[l,j]=W[:,:2]
        if not left:
            M=M.transpose(1,0,2);q=r;H=K;A=B
        else:H=H-np.diag(V(i+1,q))
        X=M.reshape(len(q),-1)
        vals=[];cols=[];qs=[]
        for a in np.unique(q):
            ii=np.flatnonzero(q==a)
            y=X[ii];e,U=np.linalg.eigh(y@y.T/2)
            vals.extend(e);cols.extend(U.T@np.eye(len(q))[ii]);qs.extend([a]*len(e))
        idx=np.argsort(vals)[::-1][:keep]
        idx=idx[np.array(vals)[idx]>1e-16]
        F=np.array(cols)[idx].T
        (L if left else R)[i+1]=(F.T@H@F,F.T@A@F,np.array(qs)[idx])
        return E[1]-E[0],1-sum(np.array(vals)[idx])
    for sweep in range(5):
        for i in range(n-1):step(i,True)
        loss=0
        for i in reversed(range(n-1)):
            g,err=step(i,False);loss=max(loss,err)
            if i==n//2-1:gap=g
        val=gap**2-(2*np.sin(np.pi/(2*(n+1)))/h)**2
        print('n keep sweep maxlost mass2',n,keep,sweep,loss,val,flush=True)
    return val
if __name__=='__main__':
    vals=[.315926998,.316364831,.31669300652338084,.3169451279084443]
    vals.extend([.3171439910561684,.317302965438814,.31743236836924194])
    vals.extend([.3175348544869916,.3176227316346365])
    for n in (38,40):
        a,b=[run(n,k) for k in (48,64)]
        if n<=26:assert abs(b-vals[(n-20)//2])<2e-5
        else:
            vals.append(b)
            for count in (4,len(vals)):
                u=np.arange(20,n+1,2,dtype=float)[-count:]
                p=np.polyfit(1/u,vals[-count:],1)[1]
                print('fit n count directErr fitErr truncChange',n,count,b*np.pi-1,p*np.pi-1,b-a,flush=True)
