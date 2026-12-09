"""Three distinguishable two-state modes, isotropic flavor-spin exchange and phase tags."""
import itertools
import numpy as np
from scipy.linalg import expm
I=np.eye(2); X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1.,-1.])
N=.5*(I-Z)
def kron3(a,b,c): return np.kron(a,np.kron(b,c))
def on(mat,k):
    terms=[I,I,I]; terms[k]=mat
    return kron3(*terms)
def swap(k,direct):
    if direct:
        m=np.eye(8,dtype=complex)
        for a in (X,Y,Z): m+=on(a,0)@on(a,k)
        return .5*m
    m=np.zeros((8,8),complex)
    for j in range(8):
        bits=list(map(int,f'{j:03b}'));bits[0],bits[k]=bits[k],bits[0]
        m[int(''.join(map(str,bits)),2),j]=1
    return m
def bath(spec):
    if spec=='cold': v=np.array([1,0,0,0],complex); return np.outer(v,v)
    if spec=='polar': v=np.array([0,0,1,0],complex); return np.outer(v,v)
    if spec=='hotA': return np.diag([.72,0,.28,0])
    if spec=='mix': return np.diag([0,.5,.5,0])
    v=np.array([0,1,1 if spec=='plus' else -1,0],complex)/np.sqrt(2)
    return np.outer(v,v.conj())
def initial(kind,prep):
    p=.5*(I+X) if kind in ('clock','sign','bell') else N
    return np.kron(p,bath(prep))
def marginal(rho,keep):
    # Explicit partial trace. The integer list keeps sites in increasing order.
    d=np.zeros((2**len(keep),)*2,complex)
    bits=list(itertools.product((0,1),repeat=3))
    for i,a in enumerate(bits):
        for j,b in enumerate(bits):
            if all(a[k]==b[k] for k in range(3) if k not in keep):
                x=sum(a[k]*2**v for v,k in enumerate(reversed(keep)))
                y=sum(b[k]*2**v for v,k in enumerate(reversed(keep)))
                d[x,y]+=rho[i,j]
    return d
def reset(rho,k,ref):
    ordered=[j for j in range(3) if j!=k]
    joined=np.kron(marginal(rho,ordered),marginal(ref,[k]))
    axes=np.argsort(ordered+[k]).tolist()
    return joined.reshape((2,)*6).transpose(*(axes+[j+3 for j in axes])).reshape(8,8)
def observable(kind,seq,prep,mode,direct=False):
    if mode=='erase-bath' and prep in ('plus','minus'): prep='mix'
    r=initial(kind,prep); ref=r.copy(); seen=set()
    total=on(N,0)+on(N,1)+on(N,2)
    reset_delta=0.
    for cell,scale,phase in seq:
        k=cell
        if mode=='renew' and k in seen:
            prev=r; r=reset(r,k,ref); reset_delta+=np.trace((r-prev)@total).real
        seen.add(k)
        # Medium phase tag precedes the contact. A common flavor rephasing is a symmetry.
        if mode=='no-phase-tag': phase=0.
        if direct:
            rz=expm(-.5j*phase*on(Z,k)); u=expm(-1j*.64*scale*swap(k,True))
        else:
            rz=np.cos(phase/2)*np.eye(8)-1j*np.sin(phase/2)*on(Z,k)
            import json
            from pathlib import Path
            population=json.loads(Path('calibration.json').read_text())['value']
            angle=np.arcsin(np.sqrt(population))*scale
            u=np.cos(angle)*np.eye(8)-1j*np.sin(angle)*swap(k,False)
        r=rz@r@rz.conj().T
        if mode=='local-products':
            rp=marginal(r,[0]); rb=marginal(r,[1,2]); r=np.kron(rp,rb)
        r=u@r@u.conj().T
    assert abs(np.trace(r)-1)<1.e-10
    assert abs(np.trace((r-ref)@total).real-reset_delta)<1.e-10
    if kind=='clock': m=on(X,0)
    elif kind in ('sign','bell'): m=on(Y,0) if kind=='sign' else on(X,0)
    elif kind=='field': m=.8*(on(N,1)+on(N,2))
    elif kind=='connected':
        a=on(N,0); b=on(N,1)
        return float(np.trace(r@a@b).real-np.trace(r@a).real*np.trace(r@b).real)
    return float(np.trace(r@m).real)
def cases(kind):
    import json
    from pathlib import Path
    stress=json.loads(Path('selection.json').read_text())['strong']
    branch=[(1,1.4,.24),(2,.74,-1.15),(1,1.35,.87)] if stress else [(1,.45,0.),(1,.48,0.)]
    yield 'partner_return' if stress else 'short_revisit',branch,'minus' if kind=='bell' else 'hotA'
    if kind=='bell':
        for prep in ('plus','minus','mix'):
            for n,seq in [('one',[(1,1.,0.)]),('one_each',[(1,1.,0.),(2,1.15,0.)]),
                    ('three',[(2,.81,.55),(1,.95,-.83),(2,1.28,.74)])]:
                yield prep+'_'+n,seq,prep
    else:
        prep='polar' if kind=='sign' else 'cold'
        yield 'identity',[(1,0.,0.)],prep
        yield 'one',[(1,1.,0.)],prep
        yield 'revisit',[(1,1.,0.),(1,.88,.72)],prep
        yield 'transfer',[(1,1.2,-.54),(2,.86,.39),(1,.65,-.63)],'hotA'
        yield 'order_flip',[(2,.92,.60),(1,1.11,1.35),(2,1.28,-.88),(1,.72,.62)],'polar'
