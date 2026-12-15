# Agent B: why A's charges cannot hop, and the standard repair (a flux register E conjugate to A).
# One face, 4 corners, one particle. Gauss generator at corner v: G_v = n_v - (E_out(v) - E_in(v)).
import numpy as np, itertools
J=1.0
# (i) A's situation: A is a c-number, the only gauge generator is n_v. Fix all n_v (exact neutrality).
Hhop=np.zeros((4,4))
for a in range(4): b=(a+1)%4; Hhop[b,a]=Hhop[a,b]=-J
for x in range(4):
    P=np.zeros((4,4)); P[x,x]=1
    print("fixed-occupation sector x=",x,"||P H P|| =",np.abs(P@Hhop@P).max())
# (ii) Promote A to an operator with conjugate E_e (integer flux register, |E|<=M). Hop a->b on edge a lowers E_a by 1.
def build(M,g2,phi=0.0):
    rng=range(-M,M+1); basis=[]; idx={}
    for x in range(4):
        for E in itertools.product(rng,repeat=4):
            n=[1 if v==x else 0 for v in range(4)]
            G=[n[v]-(E[v]-E[(v-1)%4]) for v in range(4)]
            if G==[1,0,0,0]:   # one unit of charge registered at corner 0
                idx[(x,E)]=len(basis); basis.append((x,E))
    D=len(basis); H=np.zeros((D,D),complex)
    for i,(x,E) in enumerate(basis):
        H[i,i]=g2/2*sum(e*e for e in E)
        a=x; b=(x+1)%4; E2=list(E); E2[a]-=1; E2=tuple(E2)   # forward hop on edge a
        if (b,E2) in idx:
            j=idx[(b,E2)]; H[j,i]+=-J*np.exp(-1j*phi/4); H[i,j]+=-J*np.exp(1j*phi/4)
    return basis,H
for M in [2,4,8]:
    for g2 in [0.0,0.5,2.0,8.0]:
        basis,H=build(M,g2)
        w=np.linalg.eigvalsh(H)
        print(f"M {M} g^2 {g2}: physical dim {len(basis)}, nonzero hops {np.count_nonzero(np.abs(H-np.diag(np.diag(H)))>0)//2}, lowest levels {np.round(w[:4],6)}")
# With g^2=0 the projected dynamics is a particle on the unwrapped ring (charge + its flux string);
# the winding sectors are dual to the holonomy. Check: in a holonomy eigensector Phi the ring spectrum -2J cos((Phi+2 pi m)/4) returns.
M=40; basis,H=build(M,0.0)
w=np.linalg.eigvalsh(H); print("g^2=0, M=40: band edges",round(w[0],5),round(w[-1],5),"(unwrapped ring: -2J..2J)")
