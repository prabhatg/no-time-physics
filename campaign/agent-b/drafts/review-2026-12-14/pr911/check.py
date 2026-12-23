"""Agent B replay of LAW-0429 (#911). Own code except where marked."""
import numpy as np, sys
from scipy.linalg import hadamard, expm, eigh
from scipy.sparse.csgraph import shortest_path, connected_components
rng=np.random.default_rng(429)
# 1. Energy identity: free fermions at mu=0 fill all negative levels; grand energy -sum|lambda| + tau*edges, tau=J/8, edges=tr(A^2)/2
def energy(A): lam=np.linalg.eigvalsh(A); return -abs(lam).sum()/2+(1/8)*(A**2).sum()/2   # filled negative levels: sum of lambda<0 = -sum abs/2 (tr A = 0)
H16=hadamard(16); cell=np.block([[np.zeros((16,16)),H16],[H16.T,np.zeros((16,16))]])
assert np.allclose(cell@cell,16*np.eye(32))
lam=np.linalg.eigvalsh(cell)
print("== 1. cell: A^2=16I, energy+N = %.3e; identity sum(|l|-4)^2/16 holds:"%(energy(cell)+32),
      np.isclose(energy(cell)+32,((abs(lam)-4)**2).sum()/16))
worse=0
for _ in range(300):
    B=cell.copy(); i,j=rng.choice(32,2,replace=False); B[i,j]=B[j,i]=rng.choice([v for v in (-1,0,1) if v!=B[i,j]])
    worse+= energy(B)>energy(cell)+1e-12
print("   300 random one-link edits (insert, remove or flip sign): all raise the energy:",worse==300)
# 2. Ball sizes: A's graph constructors (graphs.py, run read-only), my own checks of A^2=16I, connectivity and BFS
SKIP=len(sys.argv)>2
sys.path.insert(0,sys.argv[1]); import graphs as g
for name,H in [('cells',g.cells(2048)),('line',g.torus(1,512)),('plane',g.torus(2,24)),('space',g.torus(3,8)),('lift',g.lift(64,429))]:
    M=H.toarray(); ok=np.array_equal(M@M,16*np.eye(len(M),dtype=M.dtype))
    d=shortest_path(abs(H),unweighted=True,indices=0)
    print(f"== 2. {name:5s}: A^2=16I {ok}, components {connected_components(H)[0]}, sites within 6 hops {int((d<=6).sum())}")
# 3. Single-particle caging and the pair cubic, by direct two-body diagonalisation on the 32-site cell (signed hopping)
U=expm(-1j*cell*np.pi/4)
print("== 3. single particle returns at J t = pi/4: probability %.12f"%abs(U[0,0])**2)
I=np.eye(32); P=np.diag(np.eye(32).flatten())
for u in (8.0,):
    H2=-np.kron(cell,I)-np.kron(I,cell)-u*P
    E=np.linalg.eigvalsh(H2)
    for c in (16,):
        roots=np.roots([1,u,-64])                       # c=16 branch of E(E^2-64)+u(E^2-32+2c)=0
        print("   u=8, c=16 bright roots",np.round(roots,6),"found in two-body spectrum:",all(np.min(abs(E-r))<1e-9 for r in roots))
    print("   c=-16 bright root E=-u:",np.min(abs(E+u))<1e-9)
# 4. Proposed 32-site trial: pair launched together at site 0, probability both found together on sites 1..15 at J t = 1
for u in (0.0,8.0):
    H2=-np.kron(cell,I)-np.kron(I,cell)-u*P
    psi=expm(-1j*H2*1.0)[:,0]                          # |0,0> has index 0
    p=sum(abs(psi[i*32+i])**2 for i in range(1,16))
    print("== 4. u=%g: coincidence probability on sites 1..15 at Jt=1: %.8f"%(u,p))
