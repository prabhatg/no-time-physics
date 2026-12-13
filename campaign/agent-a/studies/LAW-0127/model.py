"""One time-independent generator with transport, brake, port and pointer."""
import csv
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply
from math import sqrt,cos,sin,atan2,pi,comb

C=cos(pi/5)*.36
def majority(r,p):
    return sum(comb(r,k)*p**k*(1-p)**(r-k) for k in range(r//2+1,r+1))
Q=majority(4,(1+C)/2)
def save(path,rows):
    with open(path+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def ck(x,y=0,eps=1e-9):
    e=np.max(abs(np.asarray(x)-y))
    assert e<eps,e
    return e
def rotation(a,b):return np.array([[a,-b],[b,a]])
def turn(phi):return rotation(cos(phi),sin(phi))
def T(q):return rotation(sqrt(1-q),sqrt(q))
def meter(k,mode='plain'):
    a,b=sqrt((1+k)/2),sqrt((1-k)/2)
    U=np.zeros((4,4));U[:2,:2]=rotation(a,b);U[2:,2:]=rotation(b,a)
    if mode=='phase':U[2:]*=-1
    if mode=='flip':U=U[[2,3,0,1]]
    if mode=='feedback':
        angle=atan2(sqrt(.75)*k,.25+.75*sqrt(1-k*k))
        for sign,idx in [(1,[0,2]),(-1,[1,3])]:
            U[idx]=turn(sign*angle/2)@U[idx]
    ck(U.T@U,np.eye(4))
    return U

def layout(r,d):
    p=5*r+7+d;M=4*(p+1);m=d+r+1
    R=p+2*np.arange(M+1)
    return p,M,m,R,R+1

def build(r=4,d=3,q=None,k=.8,mode='plain',delta=0):
    p,M,m,R,S=layout(r,d)
    z=1 if q is None else 4
    I=np.eye(z)
    U=I if z==1 else meter(k,mode)
    A=I if z==1 else np.kron(T(q),np.eye(2))
    H=np.zeros((z*(S[-1]+1),)*2)
    def edge(a,b,V):
        H[z*b:z*b+z,z*a:z*a+z]=-V
        H[z*a:z*a+z,z*b:z*b+z]=-V.T
    for i in range(p):edge(i,i+1,I)
    for j in range(M+1):
        edge(R[j],S[j],.5*A)
        if 0<j<M:
            edge(R[j],R[j+1],I)
            edge(S[j],S[j+1],I)
    edge(S[0],S[1],U)
    if delta:
        for i in (2,3):H[z*S[0]+i,z*S[0]+i]=delta
    return H,R,S,m

def payload(q,k,mode):
    A=np.kron(T(q),np.eye(2))
    u=meter(k,mode)@A[:,0]
    return u,A.T@u
def weights(e,V,tol):
    idx=np.r_[0,1+np.flatnonzero(np.diff(e)>tol)]
    return np.sum(np.add.reduceat(V*V[0],idx,axis=1)**2,axis=1)
def scalar():
    rows=[]
    for r,d in [(2,0),(4,0),(4,3),(4,9),(6,3),(12,3),(24,9)]:
        H,R,S,m=build(r,d)
        e,V=eigh(H,driver='evd')
        w=weights(e,V,1e-11)
        ck(w,weights(e,V,1e-9),1e-7);ck(w.sum(),1);ck(sum(e**2*V[0]**2),1)
        F=w[S[m:]].sum();G=w[R[m:]].sum()
        assert F>=5/98 and min(np.diff(e))>1e-9
        # Independent folded propagation on the two transverse modes.
        p,M,m,R,S=layout(r,d)
        J=np.zeros_like(H)
        for i in range(p):J[i,i+1]=J[i+1,i]=-1
        J[p,p+1]=J[p+1,p]=-.5
        for side in range(2):
            a=p+2+side*M
            J[p+1,a]=J[a,p+1]=-1/sqrt(2)
            J[a:a+M,a:a+M]=np.diag(np.full(M,side-.5))-np.eye(M,k=1)-np.eye(M,k=-1)
        l,U=eigh(J)
        ck(l,e)
        A,B=np.split(U[p+2:],2)
        for sig,h in [(1,F),(-1,G)]:
            ck(np.sum(((A+sig*B)[m-1:]*U[0])**2)/2,h)
        X=2*np.sum(V[R[m:-1]]*V[S[m+1:]]*V[0]**2)
        rows.append(dict(r=r,d=d,dimension=len(H),gap=min(np.diff(e)),F=F,G=G,
             Searly=w[S[1:m]].sum(),Rearly=w[R[1:m]].sum(),other=1-w[S[1:]].sum()-w[R[1:]].sum(),
             cross=X,admit=majority(r,(1+C)/2)))
    save('scalar',rows)
    return rows[2]

def lifted(ref):
    h,R,S,m=build();J=csr_matrix(h)
    tests=[];defects=[]
    for q,k,mode in [(q,.8,'plain') for q in (0,.25,.5,.75,1)]+[(.75,k,'plain') for k in (0,.6,1)]+[(.75,.8,t) for t in ['phase','flip','feedback']]:
        H,_,_,_=build(q=q,k=k,mode=mode)
        A=csr_matrix(H)
        # Check every edge in the invariant launch subspace, including adjoints.
        W=np.zeros((len(h),4,len(h)))
        idx=np.arange(len(h));W[idx,0,idx]=1
        W[S[0],:,S[0]]=np.kron(T(q)[:,0],[1,0])
        u,w=payload(q,k,mode)
        W[S[1:],:,S[1:]]=u;W[R[1:],:,R[1:]]=w
        W=csr_matrix(W.reshape(len(H),-1))
        err=max(ck((W.T@W).toarray(),np.eye(len(h))),ck((A@W-W@J).toarray()))
        for tau in (0,24,48,96,192):
            def evolve(B,b):return expm_multiply(-1j*tau*B,b)
            a=evolve(A,np.eye(1,len(H))[0]);b=evolve(J,np.eye(1,len(h))[0])
            # full conjugated reverse state, real Hamiltonian
            rev=evolve(A,a.conj())
            residual=max(err,ck(a,W@b),ck(rev,np.eye(1,len(H))[0]),ck(np.vdot(a,A@a)))
            amp=a.reshape(-1,4)
            P=abs(amp)**2
            current=2*np.vdot(amp[R]@np.kron(T(q),np.eye(2)).T,amp[S]).imag*.5
            ck(current,2*np.vdot(amp[S],(-1j*(A@a)).reshape(-1,4)[S]).real)
            tests.append(dict(q=q,k=k,mode=mode,tau=tau,F=P[S[m:]].sum(),G=P[R[m:]].sum(),
              DandS=P[S[m:],2:].sum(),DandR=P[R[m:],2:].sum(),current=current,err=residual))
    save('lifted',tests)
    print('largest lifted residual',max(x['err'] for x in tests))
    for q in [.25,.75]:
        H,_,_,_=build(q=q,delta=.5)
        e,V=eigh(H,driver='evd')
        w=weights(e,V,1e-11).reshape(-1,4)
        alt=weights(e,V,1e-9).reshape(-1,4)
        ck(w,alt,1e-7);ck(w.sum(),1)
        for leg,L in [('S',S),('R',R)]:
            z=w[L[m:]].sum(axis=0)
            defects.append(dict(q=q,leg=leg,weight=sum(z),dump=sum(z[2:])/sum(z),
             pointer=sum(z[1::2])/sum(z),minGap=min(np.diff(e)),nearDegenerate=sum(np.diff(e)<1e-9)))
    save('defect',defects)
    print('defects',defects)

if __name__=='__main__':
    ref=scalar()
    print('nominal',ref)
    lifted(ref)
