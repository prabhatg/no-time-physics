"""New forward evaluator in explicit charge sectors. No gain or inversion code."""
import numpy as np
def fixtures():
    for h in range(2):
        for flip in range(2):
            for seed in range(8):
                for mode in ('base','slip','gauge','context'):
                    yield h,flip,seed,mode
def source(h,flip,seed):
    rng=np.random.default_rng(18824+31*h+flip*97+seed)
    n=np.arange(7)
    if seed<3:
        def one():
            v=rng.uniform(.5,1.5,7)*np.exp(1j*(rng.uniform(-2,2)*n+.04*n**2))
            return v/np.linalg.norm(v)
        return np.outer(one(),one())[None]
    v=np.zeros((1 if seed<6 else 3,7,7),complex)
    for row in v:
        row[n[:6],5-n[:6]]=rng.normal(size=6)+1j*rng.normal(size=6)
    return v/np.linalg.norm(v)
def hardware(case):
    h,flip,seed,mode=case
    rng=np.random.default_rng(82691+h)
    couplings=rng.uniform(.24,.80,(2,2,7))
    phases=rng.uniform(-.43,.43,(2,2,7))
    alpha=np.array([.33,-.52])+.07*h
    beta=np.array([.16,-.24])*(-1)**flip
    if flip:
        couplings,phases,alpha=[w[::-1].copy() for w in (couplings,phases,alpha)]
    shift=np.array([np.pi,0]) if mode=='slip' else np.full(2,.67 if mode=='gauge' else 0.)
    phases[:,1,:]+=shift[:,None]
    alpha+=shift
    return couplings,phases,alpha,beta
def build(case,dtype=complex):
    probs,phases,alpha,beta=hardware(case)
    mats={}
    for site in range(2):
        for g in (1,2):
            u=np.eye(14,dtype=dtype)
            for n in range(g,7):
                p=probs[site,g-1,n]
                v=np.sqrt(p)*np.exp(1j*phases[site,g-1,n])
                a,b=2*n,2*(n-g)+1
                u[a,a]=u[b,b]=np.sqrt(1-p)
                u[b,a]=v
                u[a,b]=-v.conjugate()
            levels=np.arange(14)//2+g*(np.arange(14)%2)
            assert not np.any(u[levels[:,None]!=levels[None,:]])
            assert np.max(abs(u.conj().T@u-np.eye(14)))<1e-6
            mats[site,g]=u
    return mats,np.exp(1j*alpha),np.exp(1j*beta)
def compare(x,y):
    # First output probabilities at four path phases. Keep the unmatched masses.
    probs=[abs(t*x+y)**2/4 for t in (1,1j,-1,-1j)]
    z=complex(probs[0]-probs[2],probs[3]-probs[1])
    assert abs(probs[0]+probs[2]-(abs(x)**2+abs(y)**2)/2)<1e-10
    return z/abs(z),probs,1-(abs(x)**2+abs(y)**2)/2
def calibration(case):
    U,alpha,beta=build(case)
    local=[]
    for r in (0,1):
        p={g:[float(abs(U[r,g][2*(n-g)+1,2*n])**2) if n>=g else 0. for n in range(7)] for g in [1,2]}
        records={}
        for n in range(2,7):
            a=U[r,2][2*n-3,2*n]
            b=U[r,1][2*n-1,2*n]*U[r,1][2*n-3,2*n-2]*alpha[r]
            records[n]=compare(a,b)
        local.append((p,records))
    return local,compare(alpha[0]*beta[1],beta[0]**2*alpha[1])
def readings(case,g,N=4,dtype=np.complex128):
    U,_,beta=build(case,dtype)
    src=source(*case[:3]).astype(dtype)
    carrier=np.zeros((7,7,2),dtype=dtype)
    initialEnergy=np.indices((7,7)).sum(0)
    e=np.sum(abs(src)**2*initialEnergy)
    def pass_once(state):
        v=state[...,None]*np.array([1,0],dtype=dtype)
        v=np.einsum('uivj,...vbj->...ubi',U[0,g].reshape(7,2,7,2),v)
        v=np.repeat(v[None],N,axis=0)
        tags=np.exp(2j*np.pi*np.arange(N)/N)*beta[g-1]
        if case[-1]=='context' and g==2:tags=-tags
        v[...,1]*=tags.reshape((N,)+(1,)*(v.ndim-2))
        return np.einsum('uivj,...avj->...aui',U[1,g].reshape(7,2,7,2),v)
    q=pass_once(src)
    if g==2:
        y=(abs(q)**2).sum(axis=1)
        E=initialEnergy[:,:,None]+2*np.arange(2)
    else:
        y=np.stack([(abs(pass_once(q[...,k]))**2).sum(axis=2).swapaxes(0,1) for k in (0,1)],axis=-2)
        E=initialEnergy[:,:,None,None]+np.indices((2,2)).sum(0)
    axes=tuple(range(-E.ndim,0))
    err=max(np.max(abs(np.sum(y,axis=axes)-1)),np.max(abs(np.sum(y*E,axis=axes)-e)))
    return y,float(err)
