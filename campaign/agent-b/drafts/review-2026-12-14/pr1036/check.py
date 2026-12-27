# Agent B check of LAW-0487 (#1036)
import numpy as np, itertools
from fractions import Fraction as F
# controller state (a,b,c): a,b = parities of A and B visits; c toggles when A acts after an odd number of B visits
def step(s,m):
    a,b,c=s
    if m=='A': return (a^1,b,c^b)
    return (a,b^1,c)
done=lambda s: s==(0,0,1)
# exact first-passage with equal probabilities: solve linear system
S=[s for s in itertools.product((0,1),repeat=3)]
idx={s:i for i,s in enumerate(S)}
n=len(S); M=np.eye(n); r=np.ones(n)
for s in S:
    i=idx[s]
    if done(s): M[i]=0; M[i,i]=1; r[i]=0; continue
    for m in 'AB': M[i,idx[step(s,m)]]-=0.5
E=np.linalg.solve(M,r); print("mean visits from idle:",E[idx[(0,0,0)]])
# probability of finishing in exactly 4
cnt=sum(1 for seq in itertools.product('AB',repeat=4) if (lambda s:[s:=step(s,m) for m in seq][-1])((0,0,0))==(0,0,1) and all(not done(t) for t in [ (lambda q: q)(None) ] if False) or False)
def first_done(seq):
    s=(0,0,0)
    for k,m in enumerate(seq,1):
        s=step(s,m)
        if done(s): return k
    return None
p4=sum(1 for seq in itertools.product('AB',repeat=4) if first_done(seq)==4)/16; print("P(finish at 4) =",p4)
# quantum check: carrier qubit; A = CNOT(probeA -> carrier), B = CZ(probeB, carrier). Every accepted history gives CZ(probeA,probeB) and restores the carrier.
I2=np.eye(2); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1]); P0=np.diag([1,0]); P1=np.diag([0,1])
def kron(*a):
    out=np.array([[1.0]])
    for x in a: out=np.kron(out,x)
    return out
UA=kron(P0,I2,I2)+kron(P1,I2,X)   # order: probeA, probeB, carrier
UB=kron(I2,P0,I2)+kron(I2,P1,Z)
target=np.diag([1,1,1,-1])
rng=np.random.default_rng(5); bad=0; tested=0
for _ in range(3000):
    seq=[]; s=(0,0,0)
    while True:
        m='A' if rng.random()<.5 else 'B'; seq.append(m); s=step(s,m)
        if done(s) or len(seq)>60: break
    if not done(s): continue
    U=np.eye(8)
    for m in seq: U=(UA if m=='A' else UB)@U
    V=U.reshape(2,2,2,2,2,2)  # out(pa,pb,c), in(pa,pb,c)
    G=V[:,:,0,:,:,0].reshape(4,4)   # carrier |0> in, |0> out
    leak=np.abs(V[:,:,1,:,:,0]).max()
    tested+=1
    if not (np.allclose(G,target) or np.allclose(G,-target)) or leak>1e-12: bad+=1
print(f"accepted histories tested {tested}, failures {bad}")
