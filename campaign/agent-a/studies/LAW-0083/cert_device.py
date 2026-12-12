import numpy as np
from itertools import product
from hidden import rot,angles,witness,decode,ops,norm
def fixtures():
    for i in range(10):
        for label in ('visible','weak','strong','mixed'):
            for sig in ([1,-1] if label!='mixed' else [1]):
                yield i,label,sig
def apparatus(case):
    i,label,sig=case
    rng=np.random.default_rng(830210+i)
    def rand(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    def u(n):return np.linalg.qr(rand(n))[0]
    if label=='mixed':
        p=rand(4)
        p/=np.linalg.norm(p)
        W,V,D=[u(4) for _ in range(3)]
        return V@p,V@W@p,D
    alpha=dict(visible=0.,weak=.012,strong=.79)[label]
    chi=.41+.04*i
    # Visible and hidden rotations, then a common visible basis change.
    frame=u(2)
    turn=.64+.03*i
    p=np.kron(frame[:,:1],rot(.15*i)[:,:1])
    W=np.kron(frame@rot(turn)@frame.conj().T,rot(alpha))
    # Visible action aligns d with w, leaving the missing component in E.
    D=np.kron(frame@rot(turn)@frame.conj().T,rot(sig*chi))*np.exp(1j*(.21-.17*i))
    return p,W@p,D
def unit(p,w,T):
    # Select the two alternatives differing by two emitted unit probes.
    # Orthogonal charge outputs give a constant background removed by the scan.
    ports=[norm(w+t*T@p)/4 for t in angles]
    return 2*np.mean(angles.conj()*ports)
def order(p,D,T):
    return decode(witness(T@p,D@p))
def outcome(case,k,l):
    p,w,D=apparatus(case)
    t,u=2*k-1,2*l-1
    paths=[p,(t+u)*p,w*(t*u)]
    weight=sum(norm(v) for v in paths)/16
    result=[]
    for phase in angles:
        # combine at each of five final source losses
        out=[]
        for count in (-1,1):
            cells=np.zeros((5,*p.shape),complex)
            cells[:3]=paths
            cells[2:]+=count*phase*(D@np.array(paths))
            out.append(norm(cells)/(64*weight))
        result.append(out)
    assert np.max(abs(np.sum(result,axis=1)-1))<1e-10
    return np.array(result)
