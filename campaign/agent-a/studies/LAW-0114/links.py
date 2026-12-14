from scatter import *
from scipy.linalg import eigh_tridiagonal,expm
def path(sites,times,reverse=1):
    x=np.arange(-sites,sites+80)
    n=len(x)
    E,U=eigh_tridiagonal(np.full(n,3*J),np.full(n-1,-J))
    amp=np.zeros(n,complex)
    mask=(x<0)&(x>=-16)
    amp[mask]=sqrt(2/17)*sin(pi*(17+x[mask])/17)*exp(reverse*1j*pi/2*x[mask])
    a=(exp(-1j*np.outer(times,E)/h)*(U.T@amp))@U.T
    energy=3*J*(abs(a)**2).sum(1)-2*J*(a[:,1:]*a[:,:-1].conj()).sum(1).real
    assert max(abs(energy-3*J))<1e-12
    probs=abs(a)**2
    assert abs(probs.sum(1)-1).max()<1e-10
    return np.stack([probs[:,np.searchsorted([0,16,32,48],x,side='right')==i].sum(1) for i in range(5)],axis=1)
def coefficients(W,x):
    t=angle(x);j=np.arange(W);c=(W-1)/2
    psi=np.pad(sqrt(2/(W+1))*sin(pi*(j+1)/(W+1)),(0,128))
    z=np.arange(len(psi));k=np.arange(129)[:,None]
    b=psi[(z-k)%len(z)]
    y=b*exp(1j*t*(z-c-64))
    u=np.take_along_axis(y,(z+k)%len(z),axis=1)
    last=u*exp(-1j*t*(z-c))
    target=exp(1j*m*t)[:,None]*psi
    assert np.max(abs(target-last))<1e-13
    r=p@(b*y).sum(1);v=p@exp(1j*m*t)
    assert abs(r-p@(u*psi).sum(1))<1e-12
    focus=lambda C:np.linalg.norm(p@C)**2
    return np.array([1,1,r,r,v]),np.array([1,focus(b),focus(y),focus(u),focus(last)])
def verify():
    # Local four-gate chain, direct exponentiation on two clock bits and a three-level carrier.
    n=9;dim=12
    acc=[np.eye(dim,dtype=complex)]
    M=3*J*np.eye(dim*n,dtype=complex)
    for k in range(1,n):
        op=np.zeros((dim,dim),complex)
        for a0 in range(2):
            for b0 in range(2):
                for j in range(3):
                    t=.31*a0;base=6*a0+3*b0
                    l=(j+(b0 if k==1 else -b0 if k==5 else 0))%3
                    op[base+l,base+j]=exp(1j*t*(j if k==3 else -j if k==7 else 0))
        acc.append(op@acc[-1])
        M[k*dim:(k+1)*dim,(k-1)*dim:k*dim]=-J*op
        M[(k-1)*dim:k*dim,k*dim:(k+1)*dim]=-J*op.conj().T
    vec=np.zeros(dim*n,complex);vec[:dim]=np.tile([1,1j,0],4)/sqrt(8)
    expected=np.kron(exp(1j*.31*np.array([0,0,0,1])),[1,1j,0])/sqrt(8)
    assert max(abs(acc[-1]@vec[:dim]-expected))<1e-12
    clean=3*J*np.eye(n)-J*(np.eye(n,k=1)+np.eye(n,k=-1))
    errors=[]
    for t in (2,4,8,12):
        a0=expm(-1j*M*t/h)@vec
        u=expm(-1j*clean*t/h)[:,0]
        errors.append(max(abs(a0-np.concatenate([z*(A@vec[:dim]) for z,A in zip(u,acc)]))))
    print('dense link discrepancy',max(errors));assert max(errors)<1e-12
def runlinks():
    verify()
    lower=p[64]*(1-1/sqrt(1+(.2*sin(k0))**2))
    print('minimum barrier deficit',lower)
    assert lower>.0013
    f,w=table('link','rule fraction width x before shift imprint undo complete Re Im error focusB copiedFocus')
    times=np.arange(0,7.001,.125)
    hops=np.arange(-16,0)
    amp=2/17*sin(pi*(17+hops)/17)**2
    walk=np.array([np.bincount(np.searchsorted([0,16,32,48],hops+round(t*16),side='right'),amp,minlength=5) for t in times])
    chain=path(160,times*leg)
    print('margin check',abs(chain-path(320,times*leg)).max())
    for label,history in [('chain',chain),('walk',walk),('reverse',path(160,times*leg,-1))]:
        for W in [1,33,129]:
            for x in [.02,-.02]:
                C,F=coefficients(W,x)
                for t,row in zip(times,history):
                    V=row@C
                    foc=row@F
                    marked=row@np.r_[F[:3],p@p,p@p]
                    w(label,t,W,x,*row,V.real,V.imag,abs(V-C[-1]),foc,marked)
                    if label=='chain' and W==129 and x==.02 and t==int(t):print(t,row[-1],abs(V-C[-1]),foc,marked)
    f.close()
if __name__=='__main__':runlinks()
