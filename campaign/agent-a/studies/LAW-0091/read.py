"""Reader density matrices, XOR wiring, explicit swaps, thermal and sampled readouts."""
import numpy as np, json
from itertools import product
from propagate import tidy
I=np.eye(2);X=I[::-1];Y=np.array([[0,-1j],[1j,0]])
def entropy(P):
    p=P[P>0]
    return -float(p@np.log(p))
def info(P):return entropy(P.sum(0))+entropy(P.sum(1))-entropy(P)
def wire(p,z,mode,q=1/16):
    # Basis: logical GHZ branch R (0000 or 1111), independent C, flag F and D.
    initial=np.diag([1-q,q])
    logical=np.outer([1,z],[1,z.conjugate()])/2
    pair=np.kron(logical,I/2) if mode!='corr' else np.diag([.5,0,0,.5])
    before=np.kron(pair,np.kron(initial,initial))
    U=np.zeros((16,16))
    for k in range(16):
        select=(k>>3) if mode=='tag' else ((k>>2)&1)
        U[k^2^select,k]=1
    hit=U@before@U.T*p
    miss=before*(1-p)
    # Unused miss branch has no GHZ detector read. Only Z and register marginals enter.
    joint=(hit+miss).diagonal().real.reshape(2,2,2,2)
    FD=joint.sum(axis=(0,1))
    rd=joint.sum(axis=(1,2))
    markflag=np.array([a.diagonal().real.reshape(2,2,2,2).sum(axis=(0,1,3)) for a in (miss,hit)])
    # On the logical GHZ subspace a product of k Y and 4-k X has off-diagonal (-i)^k.
    def measure(rho,last):
        out=[]
        for k in (0,2,2,2,1):
            a=np.array([[0,(-1j)**k],[1j**k,0]])
            B=np.kron(a,np.eye(8))
            C=np.kron(np.eye(8),last)
            assert np.allclose(B@C,C@B)
            out.append(float(np.trace(rho@B@C).real))
        return np.array(out)
    # Tracing R kills the cross terms because 0 and 1 are orthogonal.
    assert np.trace(X)==0 and np.trace(Y)==0
    return FD,info(markflag),info(rd),measure(hit,I),measure(hit,X),measure(U.T@hit@U,I)
def refresh(P,corr):
    # Enumerate independent or correlated fresh thermal partners. No classical work identity used as input.
    gibbs=np.array([15/16,1/16])
    B=np.diag(gibbs) if corr else np.outer(gibbs,gibbs)
    levels=np.array([[0,1],[1,2]])*np.log(15)
    start=np.einsum('ij,kl->ijkl',P,B)
    end=start.transpose(2,3,0,1)
    bath=end.sum(axis=(0,1));ready=end.sum(axis=(2,3))
    work=np.sum((start-end)*levels[:,:,None,None])
    heat=np.sum((end-start)*levels[None,None,:,:])
    assert abs(work-heat)<1e-10
    return dict(Q=heat,work=work,bathS=entropy(bath)-entropy(B),correlation=info(bath),
        residual=info(ready),blankDisagree=ready[0,1]+ready[1,0])
def evaluate(row,rng):
    p=row['mark'];z=complex(*row['phase'])/p
    a={}
    N=2**18
    for mode in ['tag','decoy','corr']:
        P,f,d,raw,erased,inverse=wire(p,z,mode)
        assert abs(P.sum()-1)<1e-9
        record=dict(FD=P.tolist(),flagMI=f,branchMI=d,raw=raw.tolist(),erased=erased.tolist(),
                    inverse=inverse.tolist(),reset=refresh(P,False),badreset=refresh(P,True))
        if mode!='corr':
            shots=[]
            for v in (raw,erased,inverse):
                for eta in [1,.85]:
                    probs=eta**3*np.array([.5*(p+v),.5*(p-v)])
                    coins=[rng.multinomial(N,np.maximum([x,y,1-p*eta**3],0)).tolist() for x,y in probs.T]
                    shots.append(coins)
            record.update(shots=shots,Z=rng.multinomial(N,P.ravel()).tolist())
            record['axis']=[wire(p,z*np.exp(1j*angle),mode)[3].tolist() for angle in [-.04,.04]]
            assert np.allclose(wire(p,z,mode,0)[5],inverse)
        a[mode]=record
    return a
if __name__=='__main__':
    rng=np.random.default_rng(9101)
    print(json.dumps(tidy([[evaluate(row,rng) for row in group] for group in json.load(open('direct.json'))[1]]),separators=(',',':')))
