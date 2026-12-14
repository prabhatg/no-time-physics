"""Calibration only. The free double detector is absent."""
import numpy as np

modes = ('stable','skew','fresh','detune','copy','static','load','sector')
budgets = (18,21,24)
rates = [1/16]+[1.]*8+[1/16]+[.1]*4

def gate(n, a, b, theta, phi=0.):
    m = np.eye(n,dtype=complex)
    m[a,a] = m[b,b] = np.cos(theta)
    m[b,a] = np.exp(1j*phi)*np.sin(theta)
    m[a,b] = -m[b,a].conjugate()
    return m

def ports(i, mode, L):
    eta, beta = .41+.083*i, (-1)**i*(.29+.052*i)
    def rot(t):
        return gate(2,0,1,t)
    w = np.kron(rot(.13*i)[:,0],rot(-.07*i)[:,0])
    r = np.kron(rot(eta),np.eye(2))@w
    s = (np.kron(np.eye(2),rot(eta)) if mode=='fresh'
         else np.kron(rot(eta),np.eye(2)))@r
    d = np.exp(1j*beta)*np.kron(rot(np.pi/2),np.eye(2))@r
    twin = mode in ('static','load','sector')
    if twin:
        s,d = -s,-d
    # One conserved excitation in three equal-energy modes. Reuse orientation.
    o = (-1)**i
    a = np.arccos(1/np.sqrt(2+L)) + (.001 if mode=='skew' else 0)
    b = np.arctan2(1,np.sqrt(L))
    U = gate(3,1,2,b,-o*.39)@gate(3,0,1,a,o*.62)
    V = gate(3,0,1,-a+(.14 if mode=='detune' else 0),o*.62)@gate(3,1,2,-b,-o*.39)
    memory = np.eye(3) if mode=='copy' else np.ones((3,1))
    def detect(kind):
        phase = np.ones(3)
        if mode=='static' or mode=='load' and kind!='idle' or mode=='sector' and kind=='test':
            phase[2] = -1
        markers = [w,-r,s] if kind=='test' else [w,w,w]
        branches = np.stack([np.kron(v,y) for v,y in zip(memory,markers)])
        amp = V@((phase*U[:,0])[:,None]*branches)
        return np.sum(abs(amp)**2,axis=1)
    def plus(x,y,z):
        return np.linalg.norm(x+z*y)**2/4
    return [plus(w,r,1)], [*abs(U.T)**2,*abs(V.T)**2,
        detect('idle'),detect('loaded'),detect('test')], [
            plus(x,d,z) for x in (r,s) for z in (1,-1j)]

def observe(i,mode,power):
    N = 2**power
    family = 0 if mode in ('static','load','sector') else modes.index(mode)
    seed = 8500000+1000*power+10*i+family
    rng = np.random.default_rng(seed)
    pilot = rng.binomial(N,ports(i,mode,1)[0][0])
    L = 4*pilot/N-2
    assert L>0
    _, tables, comparisons = ports(i,mode,L)
    # Separate streams so changed idle probabilities cannot move test draws.
    rows = [np.random.default_rng([seed,j+1]).multinomial(N,p/sum(p))
            for j,p in enumerate(tables)]
    quad = rng.binomial(N,comparisons)
    return dict(pilot=pilot, counts=np.array(rows).tolist(),quad=quad.tolist(),
                lost=rng.negative_binomial(N,rates).tolist())
