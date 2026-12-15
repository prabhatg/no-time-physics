# Agent B: the commuting-loop obstruction, exactly, on one face with one charge and an integer flux register.
# H = -J sum (hop dressed by link shift) + (gE2/2) sum E^2 + (1/gB2) magnetic term (optional).
# Plaquette operator U_p shifts every E on the loop by +1 (product of link raising operators).
import numpy as np, itertools
J=1.0
def build(M,gE2):
    rng=range(-M,M+1); basis=[]; idx={}
    for x in range(4):
        for E in itertools.product(rng,repeat=4):
            n=[1 if v==x else 0 for v in range(4)]
            if [n[v]-(E[v]-E[(v-1)%4]) for v in range(4)]==[1,0,0,0]:
                idx[(x,E)]=len(basis); basis.append((x,E))
    D=len(basis); H=np.zeros((D,D)); Up=np.zeros((D,D))
    for i,(x,E) in enumerate(basis):
        H[i,i]=gE2/2*sum(e*e for e in E)
        E2=list(E); E2[x]-=1; E2=tuple(E2)
        if ((x+1)%4,E2) in idx: j=idx[((x+1)%4,E2)]; H[j,i]-=J; H[i,j]-=J
        E3=tuple(e+1 for e in E)
        if (x,E3) in idx: Up[idx[(x,E3)],i]=1
    return basis,H,Up
M=6
for gE2 in [0.0,0.25,1.0]:
    b,H,Up=build(M,gE2)
    # compare only on states whose shift stays inside the register, to avoid truncation edges
    inside=[i for i,(x,E) in enumerate(b) if max(abs(e) for e in E)<=M-2]
    C=(H@Up-Up@H)[np.ix_(inside,inside)]
    # loop response: <psi(t)| U_p |psi(t)> - <psi|U_p|psi> for a packet in the middle of the register
    w,V=np.linalg.eigh(H)
    psi=np.zeros(len(b)); psi[[i for i,(x,E) in enumerate(b) if x==0 and max(map(abs,E))<=1]]=1; psi/=np.linalg.norm(psi)
    def ev(t):
        p=V@(np.exp(-1j*w*t)*(V.T@psi)); return (p.conj()@Up@p).real
    print(f"gE^2 {gE2}: max |[H,U_p]| on interior {np.abs(C).max():.3e}; <U_p>(t=0,1,3) {ev(0):.6f} {ev(1):.6f} {ev(3):.6f}")
