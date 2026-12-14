"""Explicit quantum switches with a finite kinetic energy band. Real Chebyshev recurrence."""
from transfer import *
from scipy.sparse import diags,kron,eye,csr_matrix
from scipy.special import jv
from scipy.linalg import expm
from multiprocessing import Pool
def marker(L):
    r=np.arange(L+1)/L
    j=np.arange(1,L+1)
    t=pi/2*np.sqrt(j*(L+1-j))
    return diags([t,t],[-1,1],format='csr'),8*r*(1-r)
def prepare(L,n):
    K,w=marker(L)
    H=np.kron(K.toarray(),np.eye(2))
    V=np.kron(np.diag(w),np.array([[0,-1j],[1j,0]]))*pi/4*sqrt(n/4)
    v=expm(-1j*(H+V))[:,0]
    a=v.reshape(L+1,2)
    dp=np.vdot(v,H@v).real*h/4
    off=-np.vdot(v,V@v).real*h/4
    assert abs(dp-off)<1e-10
    return a.T@a.conj(),1-np.linalg.norm(a[-1])**2,dp
def evolve(H,X,radius,offset):
    # Uniform spectral enclosure via the norms of the three summands.
    n=int(np.ceil(radius+18*radius**(1/3)+30))
    c=2*jv(np.arange(n+1),radius)*(-1j)**np.arange(n+1)
    c[0]*=.5
    A=(H-offset*eye(len(X),format='csr'))/radius
    a=X;b=A@a
    y=c[0]*a+c[1]*b
    for coefficient in c[2:]:
        a,b=b,2*(A@b)-a
        y+=coefficient*b
    err=abs(y.conj().T@y-np.eye(X.shape[1])).max()
    assert err<1e-9
    return y,err,n
def meter_run(job):
    L,bands,site,choice=job
    t=7.5*lapse[site]
    X,H=pulses.orbital(site,bands)
    dim=len(H)
    Q=np.eye(9,k=1)+np.eye(9,k=-1)
    angle=pi/4 if not site else np.arccos((1-2*choice)/sqrt(3))/2
    K,w=marker(L)
    C=kron(K,eye(dim),format='csr')
    D=diags(np.tile(H*t/h,L+1),format='csr')
    V=kron(diags(w),csr_matrix(np.kron(X,Q)),format='csr')*angle
    initial=np.array([4] if site==0 else [1,2,3,4])
    ids=np.stack([initial,bands*9+initial-1],axis=1).ravel()
    B=np.zeros((dim*(L+1),len(ids)));B[ids,np.arange(len(ids))]=1
    sign=np.tile(np.repeat([1.,-1.],9*bands),L+1)
    end=np.zeros(len(sign));end[-dim:]=1
    leak=np.tile(np.repeat(np.arange(bands)>0,9),2*(L+1))
    excess=np.tile(H,L+1)
    sums=np.zeros((7,len(ids),len(ids)),complex)
    norm=balance=0.
    for factor,p in zip([.99,1,1.01],[.25,.5,.25]):
        maxfree=max(H)*t/h
        Y,err,degree=evolve(C+D+factor*V,B,L*pi/2+maxfree/2+4*angle*factor,maxfree/2)
        norm=max(err,norm)
        A=Y.conj().T
        obs=lambda a:(A*a)@Y
        dK=A@(C@Y)*h/t
        dH=obs(excess)-np.diag(H[ids])
        disconnect=-A@(V@Y)*factor*h/t
        balance=max(balance,np.max(abs(disconnect-dK-dH)))
        sums+=p*np.array([obs(1+end*(sign-1)),obs(sign),obs(leak),obs(1-end),dK,dH,disconnect])
    assert balance<1e-10
    ops={}
    for ix,n in enumerate(initial):
        for setting in ([0,1] if not site else [choice]):
            phi=-pi/2 if not site and setting==1 else 0.
            phase=(1j*np.exp(-1j*phi))**np.array([n,n-1])
            sl=slice(2*ix,2*ix+2)
            ops[site,setting,n]=sums[:,sl,sl]*phase[None,:,None]*phase.conj()[None,None,:]
    return job,ops,[len(B),len(ids),degree,norm,balance]
def score(L,ops):
    c=Setup()
    prep={n:prepare(L,n) for n in range(1,5)}
    corr=np.zeros((2,2,2));stats=np.zeros((5,2,2));pmiss=np.zeros(2)
    enabled=np.zeros(2);stock=np.zeros(2)
    for n,arm,got,p in records(c):
        if not n or not arm:
            corr+=p;continue
        active=np.array([int(got),1])
        enabled+=p*active
        pmiss+=p*np.array([prep[4][1],prep[n][1]])*active
        R=np.kron(prep[4][0],prep[n][0])*channel(c,n,got)[0]
        r=R.reshape(2,2,2,2)
        op=np.array([[ops[j,k,count] for k in range(2)] for j,count in enumerate((4,n))])
        if not got:
            op[0]=0;op[0,:,:2]=np.eye(2)
        for i in range(2):corr[i]+=p*np.einsum('ijkl,aki,blj->ab',r,op[0,:,i],op[1,:,i]).real
        loc=np.stack([np.einsum('ijkj->ik',r),np.einsum('ijil->jl',r)])
        stats+=p*np.einsum('sij,saxji->xsa',loc,op[:,:,2:]).real
    stock=pi*L*h/(2*7.5*lapse)
    scores=[u.ravel()@[1,1,1,-1] for u in corr]
    return [*scores,*corr[0].ravel(),*(stats[:2]/enabled[None,:,None]).ravel(),*stats[2:].mean(axis=2).ravel(),*(pmiss/enabled),*stock,pi*L*h/8]
if __name__=='__main__':
    combos=[(L,4) for L in (8,16,32,64,128)]+[(L,8) for L in (32,128)]
    out,put=table('pointer','L bands S blind S00 S01 S10 S11 leakA0 leakA1 leakB0 leakB1 missA0 missA1 missB0 missB1 dKA dKB dHA dHB offA offB prepMissA prepMissB stockA stockB stockPrepEach')
    audit,save=table('matrix','L bands site setting dim inputs degree unitarity balance')
    with Pool(5) as pool:
        ops={}
        for job,values,row in pool.imap(meter_run,[(l,m,j,k) for l,m in combos for j,k in [(0,0),(1,0),(1,1)]]):
            save([*job,*row]);ops.update(values)
            if job[-2:]==(1,1):
                vals=score(job[0],ops)
                put([*job[:2],*vals]);ops={}
                print(*job[:2],'S',*vals[:2],'leak',max(vals[6:10]),'end miss',max(vals[10:14]),flush=True)
    out.close();audit.close()
