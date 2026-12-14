"""Unfiltered local energy exchange after propagation. Full cross-sector coherences."""
from model import *
from scipy.linalg import eigh
from multiprocessing import Pool
def input_state(L=512):
    (omega,J,W,_),_=line_data(L)
    n=9
    k,u,v,w,M,D,N=sector(n)
    i,a,j,b=np.indices((2,n,2,n)).reshape(4,-1)
    label=i*2+j
    r=np.zeros((324,324),complex)
    for l in range(34):
        idx=l*100+(a+i)*10+b+j
        amp=w[idx,label]
        F=((1-2*np.stack([i,j],axis=1))*N[idx]*[fA,fB])@J/D[idx,None]
        beta=F/np.sqrt(2*h*omega**3)
        z=omega*D[idx,None]*T
        alpha=beta*(1-np.exp(-1j*z))
        phase=np.sum(beta**2*(z-np.sin(z)),axis=1)-(M[idx]-1.3)*T/h
        p=amp*np.exp(1j*phase-.5*np.sum(abs(alpha)**2,axis=1))
        r+=p[:,None]*p.conj()[None,:]*np.exp(alpha@alpha.conj().T)
    assert abs(np.trace(r)-1)<1e-9 and np.linalg.eigvalsh(r).min()>-1e-10
    num=10*(i+a)+j+b
    rp=r*(num[:,None]==num[None,:])
    reduced=rp.reshape(18,18,18,18)
    block=np.zeros((100,4,4),complex)
    for row in range(324):
        col=np.where(num==num[row])[0]
        block[num[row],label[row],label[col]]=rp[row,col]
    refdata=np.loadtxt('blocks.csv',delimiter=',',skiprows=1)[:,2:].copy().view(complex).reshape(100,4,4)
    print('direct block discrepancy',abs(block-refdata).max(),flush=True)
    assert abs(block-refdata).max()<1e-10
    return np.array([r,rp]).reshape(2,18,18,18,18)
@lru_cache(None)
def orbital(site,bands):
    n=193
    stiffness,lam=material[site]
    a=stiffness*((n+1)/2)**2
    z=np.linspace(-1,1,n+2)[1:-1]
    R=gap[site]
    E,V=eigh_tridiagonal(2*a-R*(1+lam*z)/2,-a*np.ones(n-1),select='i',select_range=(0,bands-1))
    V[:,0]=abs(V[:,0])
    E=E-E[0]
    X=V.T@V[::-1]
    d0=sqrt(1-angle*angle)
    X=np.block([[angle*np.eye(bands),d0*X],[d0*X.T,-angle*np.eye(bands)]])
    levels=np.r_[E,E+R].repeat(9)+np.tile(R*np.arange(9),2*bands)
    return X,levels
def analyze(site,setting,dt,bands,filtered=False):
    X,H=orbital(site,bands)
    a=([pi/2,pi/2] if site==0 else np.arccos([1/sqrt(3),-1/sqrt(3)]))[setting]/2
    phi=-pi/2 if site==0 and setting==1 else 0.
    S=1j*np.exp(-1j*phi)*np.eye(9,k=-1)
    L=np.kron(X,S+S.conj().T)
    ids=np.r_[0:9,9*bands:9*bands+9]
    if filtered:L*=abs(H[:,None]-H[None,:])<1e-13
    sign=np.repeat([1.,-1.],9*bands)
    avg=np.zeros((3,18,18),complex)
    for rate,p in zip([.99,1.,1.01],[.25,.5,.25]):
        E,V=eigh(np.diag(H*dt/h)+rate*a*L)
        U=V@(np.exp(-1j*E)[:,None]*V[ids].conj().T)
        avg[0]+=p*(U.conj().T*sign)@U
        avg[1]+=p*(np.eye(18)-U[ids].conj().T@U[ids])
        avg[2]+=p*((U.conj().T*H)@U-np.diag(H[ids]))
    return avg
def trial(params):
    bands,dt,filtered=params
    ops=np.array([[analyze(site,setting,dt,bands,filtered) for setting in (0,1)] for site in (0,1)])
    rows=[]
    for dephased,r in enumerate(states):
        ma=np.einsum('ijkj->ik',r);mb=np.einsum('ijil->jl',r)
        E=np.einsum('ijkl,aki,blj->ab',r,ops[0,:,0],ops[1,:,0]).real
        S=E[0,0]+E[1,0]+E[0,1]-E[1,1]
        data=np.einsum('sij,saxji->xsa',np.stack([ma,mb]),ops).real
        rows.append([bands,dt,int(filtered),dephased,*E.flat,S,*data[1:].flat,dt/min(NA,NB)])
        if filtered:
            assert abs(S-2.2303969420070695)<1e-9 and abs(data[1:]).max()<1e-10
    return rows
if __name__=='__main__':
    states=input_state()
    tasks=[(4,4,True)]+[(m,t,False) for m in (4,8,16,32) for t in (.1,1,4,8,16,32,64,128) if m<32 or t in (.1,4,128)]
    out,put=table('pulse','bands dt filtered dephased E00 E01 E10 E11 S leakA0 leakA1 leakB0 leakB1 workA0 workA1 workB0 workB1 outerDuration')
    with Pool(4) as pool:
        for rows in pool.imap(trial,tasks):
            for row in rows:put(row)
            print(*rows[0][:3],rows[0][8],rows[1][8],'max leak',max(rows[0][9:13]),flush=True)
    out.close()
