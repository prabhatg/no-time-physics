"""Complete first-click receiver states for the T15 two-arm graph."""
import numpy as np
from scipy.linalg import eigh, expm, solve_continuous_lyapunov, svd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

LENGTH = 32
GRAPH = 8
N_POS = GRAPH + LENGTH
GROUPS = {"near": np.arange(GRAPH, GRAPH + 2), "far": np.arange(GRAPH + 2, N_POS)}


def position_hamiltonian(arms, weights, connected):
    a, b, c = weights
    assert all(len(s) == 3 and set(s) <= set(".AB") for s in arms)
    spatial = np.zeros((N_POS, N_POS))
    for walk, strength in [([0,2,3,4,1],[a,1,1,c]), ([0,5,6,7,1],[b,1,1,1])]:
        for i,j,w in zip(walk,walk[1:],strength):
            spatial[i,j] = spatial[j,i] = -w
    if connected:
        spatial[1,GRAPH] = spatial[GRAPH,1] = -1
    for i in range(GRAPH,N_POS-1):
        spatial[i,i+1] = spatial[i+1,i] = -1
    h = np.kron(spatial, np.eye(3))
    for site, label in enumerate(arms[0]+arms[1], start=2):
        if label in "AB":
            j,g = (1,2/3) if label=="A" else (2,1.)
            h[3*site,3*site+j] = h[3*site+j,3*site] = g
    return h


def balance(arms, weights, kappa, connected=True):
    h = position_hamiltonian(arms, weights, connected)
    en, vec = eigh(h)
    groups = np.split(np.arange(len(h)), np.flatnonzero(np.diff(en)>1e-10)+1)
    blocks, kept, removed = [], [], []
    for group in groups:
        space = vec[:,group]
        rows = space[3*GRAPH:]
        _,s,vh = svd(rows, full_matrices=False)
        use = s > 1e-10
        kept.extend(s[use])
        removed.extend(s[~use])
        if np.any(use):
            blocks.append(space@vh[use].T)
    basis = np.column_stack(blocks)
    initial = basis[0]
    chain = basis[3*GRAPH:]
    gen = -1j*(basis.T@h@basis) - (kappa/2)*(chain.T@chain)
    slow = -np.max(np.linalg.eigvals(gen).real)
    if slow <= 0:
        raise ArithmeticError("Projected generator includes a nondecaying component.")
    source = np.outer(initial,initial)
    x = solve_continuous_lyapunov(gen,-source)
    residual = np.linalg.norm(gen@x + x@gen.conj().T + source, ord="fro")
    out = {}
    for key, sites in GROUPS.items():
        detectors = basis.reshape(N_POS,3,-1)[sites]
        out[key] = kappa*sum(d@x@d.T for d in detectors)
    dark = 1 - np.dot(initial,initial)
    return out, dark, dict(bright_dim=basis.shape[1], min_bright_detector_singular=min(kept),
                           max_omitted_detector_singular=max(removed, default=0.),
                           slowest_amplitude_decay=slow, lyapunov_residual=residual)


def internal_generator(arms, weights, kappa, connected):
    """Independent assembly in an internal-major basis with reordered positions."""
    # Each arm then chain then port then launch. No calls to position_hamiltonian.
    chain = list(range(6,38))
    port, launch = 38,39
    hop = []
    a,b,c = weights
    transitions = []
    for start, word, links in [(0,arms[0],(a,1,1,c)),(3,arms[1],(b,1,1,1))]:
        path = [launch,*range(start,start+3),port]
        hop.extend((i,j,w) for i,j,w in zip(path,path[1:],links))
        for k,label in enumerate(word,start=start):
            if label=="A":
                transitions.append((k,k+N_POS,-2j/3))
            if label=="B":
                transitions.append((k,k+2*N_POS,-1j))
    hop.extend((i,j,1) for i,j in zip(chain,chain[1:]))
    if connected:
        hop.append((port,chain[0],1))
    transitions.extend((i+p*N_POS,j+p*N_POS,1j*w) for i,j,w in hop for p in range(3))
    rows,cols,values=zip(*transitions)
    monitored = tuple(i+p*N_POS for i in chain for p in range(3))
    g = coo_matrix((values+values+(-kappa/2,)*len(monitored),
                    (rows+cols+monitored, cols+rows+monitored)),shape=(3*N_POS,3*N_POS))
    return g.tocsr(), launch, chain


def timed(arms, weights, kappa, dark, connected=True):
    """Finite full-space no-click propagation, independent of the Lyapunov solve."""
    g,launch,chain = internal_generator(arms,weights,kappa,connected)
    vec = np.eye(3*N_POS)[:,launch]
    nodes,ws = np.polynomial.legendre.leggauss(16)
    x = np.zeros((3*N_POS,3*N_POS), complex)
    for z,w in zip(nodes,ws):
        state = expm_multiply(g*((z+1)/2),vec)
        x += (w/2)*np.outer(state,state.conj())
    step = expm(g.toarray())
    history=[]
    for e in range(21):
        t = 2**e
        surv = np.vdot(step[:,launch],step[:,launch]).real
        mats={}
        for key,sites in [("near",chain[:2]),("far",chain[2:])]:
            total=np.zeros((3,3), complex)
            for i in sites:
                ids=i+N_POS*np.arange(3)
                total+=x[np.ix_(ids,ids)]
            mats[key]=kappa*total
        near,far = (mats[key].trace().real for key in ("near","far"))
        history.append(dict(t=t,near=near,far=far,survival=surv,bright_remaining=surv-dark,
                            probability_error=abs(near+far+surv-1)))
        if (t>=64 and surv-dark<=1e-10) or e==20:
            return mats, history
        x += (step@x)@step.conj().T
        step = step@step
    raise AssertionError("Time-doubling cutoff was bypassed.")


def analyses(matrix):
    mass = matrix.trace().real
    rho = matrix/mass
    result, hist = {}, {}
    for j,name in ((1,"A"),(2,"B")):
        result["Q_"+name] = -2*rho[j,0].imag
        result["X_"+name] = 2*rho[j,0].real
        result["p_"+name] = rho[j,j].real
        for mode,phase in (("Q",-1j),("X",1)):
            two = []
            for sign in (1,-1):
                eig = np.zeros(3,complex)
                eig[0] = 1/np.sqrt(2)
                eig[j] = sign*phase/np.sqrt(2)
                two.append(np.vdot(eig,rho@eig).real)
            hist[mode+"_"+name] = [two[0],rho[3-j,3-j].real,two[1]]
    return result, hist
