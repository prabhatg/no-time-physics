"""Two-plaquette compact U(1) Hamiltonian in an integer Gauss-law basis."""
from itertools import product
import numpy as np
from scipy.sparse import coo_matrix

# Lower, upper, then vertical links. D measures incoming minus outgoing.
EDGES = [(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
INCIDENCE = np.zeros((6,7),dtype=int)
for i,(tail,head) in enumerate(EDGES):
    INCIDENCE[tail,i],INCIDENCE[head,i]=-1,1
CYCLES = np.array([[-1,0,1,0,1,-1,0], [0,-1,0,1,0,1,-1]])
TREE = np.zeros((6,7),dtype=int)
for x in range(6):
    TREE[x,:x%3]=1
    if x>=3:
        TREE[x,4+x%3]=1

class Ladder:
    def __init__(self, cut, magnetic, hop, pinned=None):
        self.sites = tuple(range(6)) if pinned is None else (pinned,)
        self.states = list(product(self.sites,range(-cut,cut+1),range(-cut,cut+1)))
        self.index = {s:i for i,s in enumerate(self.states)}
        self.vertex = np.array([x for x,m,n in self.states])
        self.flux = np.array([TREE[x]+np.array([m,n])@CYCLES for x,m,n in self.states])
        rows,cols,values = [],[],[]
        for col,(x,m,n) in enumerate(self.states):
            terms = [((x,m,n),self.flux[col]@self.flux[col]/2)]
            if magnetic:
                for sign in (-1,1):
                    terms.extend([((x,m+sign,n),-magnetic/2),((x,m,n+sign),-magnetic/2)])
            if hop:
                for link,(a,b) in enumerate(EDGES):
                    if x not in (a,b):
                        continue
                    y,sign=(b,1) if a==x else (a,-1)
                    # The upper two links are chords, so their fluxes equal (m,n).
                    terms.append(((y,m+sign*(link==2),n+sign*(link==3)),-hop))
            for state,value in terms:
                row=self.index.get(state)
                if row is not None:
                    rows.append(row); cols.append(col); values.append(value)
        n=len(self.states)
        self.H=coo_matrix((values,(rows,cols)),shape=(n,n)).tocsr()
        delta=self.H-self.H.T
        assert not delta.count_nonzero(), "non-Hermitian boundary"
        rho=np.eye(6,dtype=int)[self.vertex]-np.eye(6,dtype=int)[0]
        self.gauss_error=abs(self.flux@INCIDENCE.T-rho).max()
        assert self.gauss_error==0
        # For every off-diagonal matrix element check electric flux changed by the
        # traversed edge (matter) or by exactly one elementary circulation (gauge).
        for a,b in zip(*self.H.nonzero()):
            if a>=b:
                continue
            diff=self.flux[b]-self.flux[a]
            if self.vertex[a]!=self.vertex[b]:
                assert np.abs(diff).sum()==1
            else:
                assert any(np.array_equal(diff,sgn*cyc) for cyc in CYCLES for sgn in (-1,1))

    def launch(self):
        v=np.zeros(len(self.states))
        v[self.index[0,0,0]]=1.
        return v
