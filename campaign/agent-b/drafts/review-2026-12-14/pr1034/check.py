# Agent B check of LAW-0486 (#1034)
import itertools, numpy as np
# 1. Ceiling 1/8: covariant two-level phase readout density (1+cos x)/(2pi) has first moment q
x=np.linspace(-np.pi,np.pi,200001); dens=(1+np.cos(x))/(2*np.pi)
q=np.trapz(np.cos(x)*dens,x); print("q =",round(q,6),"; two-clock amplitude q^2*q^2/2... per A: v*4^-d/2 at d=1 ->",(q*q)/2)
print("z of 0.40 +- 0.04 against 0.125:",(0.40-0.125)/0.04)
# 2. Ladder gaps: a reference on levels 0..L pays +-1 per qubit gate. Exact interior behaviour for every
#    sequence of k gates needs no boundary hit; nonzero first harmonic needs two adjacent occupied levels.
def ok(L,k):
    for start in range(L):           # support {start,start+1}
        good=True
        for seq in itertools.product((-1,1),repeat=k):
            lo,hi=start,start+1
            for s in seq:
                lo+=s; hi+=s
                if lo<0 or hi>L: good=False;break
            if not good: break
        if good: return True
    return False
for k in range(1,7):
    L=next(L for L in range(1,40) if ok(L,k)); print(f"k={k}: minimum gaps {L} (2k+1 = {2*k+1})")
# 3. Classical random phase reproduces a twirled (phase-covariant) reference: Ramsey parity of two qubits
#    with a shared uniform phase, quantum reference |+> on a large ladder vs classical phase average.
rng=np.random.default_rng(0); phis=rng.uniform(0,2*np.pi,200000); delta=0.7
print("shared classical phase, parity mean =",round(np.mean(np.cos(phis+delta)*np.cos(phis))*2,3),"vs cos(delta)/1 =",round(np.cos(delta),3))
