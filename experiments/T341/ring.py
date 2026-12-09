"""One-dimensional Z3 gauge field with two spinless staggered fermions on a ring."""
import itertools
from functools import lru_cache
import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.sparse.linalg import expm_multiply

N=4
BKG=(1,0,1,0)
def occ(n): return tuple((n>>i)&1 for i in range(N))
def code(f): return sum(e*3**i for i,e in enumerate(f))
def decode(z): return tuple((z//3**i)%3 for i in range(N))
def valid(n,f):
    return all((f[i]-f[(i-1)%N]-occ(n)[i]+BKG[i])%3==0 for i in range(N))

@lru_cache(None)
def physical():
    # Build the Gauss space by solving the constraint from each cut label.
    basis=[]
    for n in range(1<<N):
        if n.bit_count()!=2: continue
        charge=np.array(occ(n))-BKG
        for cut in range(3):
            flux=tuple((cut+int(x))%3 for x in np.cumsum(charge))
            basis.append((n,flux))
    return basis

@lru_cache(None)
def hamiltonians(full,fermi):
    if not full:
        basis=physical(); count=len(basis)
        bonds=np.zeros((N,count,count),complex)
        electric=np.zeros(count); mass=np.zeros(count)
        for j,(n,f) in enumerate(basis):
            o=occ(n); electric[j]=sum(0 if x==0 else 1.5 for x in f)
            mass[j]=sum((-1)**i*x for i,x in enumerate(o))
            for i in range(N):
                k=(i+1)%N
                if o[i]==1 and o[k]==0:
                    g=list(f); g[i]=(g[i]-1)%3
                    ni=n^(1<<i)^(1<<k)
                    sign=-1 if fermi and i==3 else 1
                    bonds[i,basis.index((ni,tuple(g))),j]=sign
        return np.diag(electric),np.diag(mass),bonds
    matter=1<<N; gauge=3**N
    creation=[]
    for i in range(N):
        a=sparse.lil_matrix((matter,matter))
        for n in range(matter):
            if n&(1<<i): continue
            sign=(-1)**((n&((1<<i)-1)).bit_count()) if fermi else 1
            a[n|1<<i,n]=sign
        creation.append(a.tocsr())
    bonds=[]
    for i in range(N):
        rows=[]
        for z in range(gauge):
            f=list(decode(z)); f[i]=(f[i]-1)%3
            rows.append(code(f))
        shift=sparse.coo_matrix((np.ones(gauge),(rows,range(gauge))),shape=(gauge,gauge))
        bonds.append(sparse.kron(creation[(i+1)%N]@creation[i].T,shift,format='csr'))
    ed=np.array([sum(1-np.cos(2*np.pi*x/3) for x in decode(z)) for z in range(gauge)])
    md=np.array([sum((-1)**i*o for i,o in enumerate(occ(n))) for n in range(matter)])
    return sparse.diags(np.tile(ed,matter)),sparse.diags(np.repeat(md,gauge),dtype=float),bonds

def state0(full,prep):
    basis=physical(); state=np.zeros(16*81 if full else len(basis),complex)
    for f in range(3):
        amp=(1 if f==0 else 0) if prep=='sharp' else np.exp(2j*np.pi*f*int(prep)/3)/np.sqrt(3)
        if full: state[5*81+code([f]*4)]=amp
        else: state[basis.index((5,(f,)*4))]=amp
    return state

def apply(full,fermi,g,m,j,phi,cut,duration,state):
    electric,mass,bonds=hamiltonians(full,fermi)
    h=g*electric+m*mass
    for i,b in enumerate(bonds):
        c=-j*np.exp(1j*phi*(i==3))*(cut if i==3 else 1)
        bdag=b.conj().T
        h = h+c*b+c.conjugate()*bdag
    if full: return expm_multiply((-1j*duration)*h,state)
    w,v=eigh(h)
    return v@(np.exp(-1j*duration*w)*(v.conj().T@state))

def projected(full,state):
    if not full: return state
    small=np.array([state[n*81+code(f)] for n,f in physical()])
    assert abs(np.vdot(state,state)-np.vdot(small,small))<2e-11
    return small

def reading(kind,schedule,prep,mode,full=False):
    fermi=mode!='boson'
    initial=state0(full,prep)
    paths=[initial]
    for k,(g,m,j,phi,cut,dur) in enumerate(schedule):
        if not full:
            import json
            from pathlib import Path
            ref=json.loads(Path('calibration.json').read_text())['value']
            j=j/.77*np.arcsin(np.sqrt(ref))
        if mode=='static-string': g=0.
        if mode=='mean-phase': phi=sum(row[3]*row[5] for row in schedule)/sum(row[5] for row in schedule)
        paths=[apply(full,fermi,g,m,j,phi,cut,dur,psi) for psi in paths]
        if k==0 and (kind=='meter' or mode=='dephase-first') and mode!='transparent-meter':
            # An unread projective electric measurement on the cut link.
            cuts=(np.tile(np.repeat(np.arange(3),27),16) if full else np.array([f[3] for n,f in physical()]))
            paths=[psi*(cuts==e) for psi in paths for e in range(3)]
    paths=[projected(full,psi) for psi in paths]
    weights=sum(abs(psi)**2 for psi in paths)
    assert abs(sum(weights)-1)<3e-10
    basis=physical(); start=projected(full,initial)
    if kind=='boundary' or kind=='meter':
        return float(sum(w for (n,_),w in zip(basis,weights) if n==5))
    if kind=='string':
        return float(sum(w*sum(1 if e else 0 for e in f) for (_,f),w in zip(basis,weights)))
    if kind=='order':
        # Prepare a reference arm idling in the same initial gauge-matter state.
        return float(np.vdot(start,paths[0]).imag)
    if kind=='coherence':
        return float(sum(abs(np.vdot(start,v))**2 for v in paths))
    raise ValueError(kind)
