"""Exact local commutator and second-order ring reduction, numerical ED.
Units of quartet hopping for Q, direct exchange hopping for D."""
import numpy as np
from itertools import combinations
from math import pi,cos,log
def raise1(j):
    M=np.zeros((16,16),int)
    for col in range(16):
        if not col>>j&1:M[col|1<<j,col]=1
    return M
a,c,b,d=[raise1(i) for i in range(4)]
E,F=a@c,b@d
I=np.eye(16,dtype=int)
N=a@a.T+c@c.T
P=(I-2*a@a.T)@(I-2*c@c.T)
T=a@b.T+c@d.T
T=T+T.T
assert np.array_equal(E@E.T-E.T@E,N-I)
assert np.array_equal(T@E-E@T,(T@F+F@T)@P)
print('local commutator nonzeros',np.count_nonzero(T@E-E@T))
for u in [-1,1]:
    for v in [-1,1]:
        allowed=(I+u*v*P)//2
        error=(T@(u*E-v*F)-(u*E+v*F)@T)@allowed
        assert not error.any()
# For either sign, the two states of a single live paired hop each cost 3J.
ix=[0,3,12,15]
H2=-2*(T@T)[np.ix_(ix,ix)]
assert H2.tolist()==[[0,0,0,0],[0,-4,-4,0],[0,-4,-4,0],[0,0,0,0]]
print('bond times 3J/h²',H2.tolist())
def ed(L,N,quartet):
    cfg=[sum(1<<i for i in c) for c in combinations(range(L),N)]
    lookup={x:i for i,x in enumerate(cfg)}
    H=np.zeros((len(cfg),len(cfg)))
    current=H.copy()
    for j,x in enumerate(cfg):
        for i in range(L):
            a,b=1<<i,1<<((i+1)%L)
            if x&a and not x&b:
                k=lookup[x^a^b]
                H[k,j]=H[j,k]=-1
                if quartet:H[k,k]-=1;H[j,j]-=1
                current[k,j]=1/L
                current[j,k]=-1/L
    off=H-np.diag(np.diag(H))
    # Real antiperiodic seam, sign reversed only on wrapping transitions.
    anti=H.copy()
    for j,x in enumerate(cfg):
        if x&1 and x>>(L-1)==0:
            k=lookup[x^1^(1<<(L-1))]
            anti[j,k]=anti[k,j]=1
    w,U=np.linalg.eigh(H)
    wa=np.linalg.eigvalsh(anti)
    ground=U[:,0]
    assert np.linalg.norm(H@ground-w[0]*ground)<1e-10
    # Rayleigh-Schrödinger exact derivative evaluated with numerical eigenpairs
    stiffness=L*(-ground@off@ground/L**2-2*sum((U[:,1:].T@current@ground)**2/(w[1:]-w[0])))
    assert stiffness>0 and wa[0]>w[0]
    if N==1:
        assert abs(wa[0]-w[0]-2*(1-cos(pi/L)))<1e-11
        assert abs(stiffness-2/L)<1e-10
    if not quartet:
        assert abs(stiffness-2*np.sin(np.pi*N/L)/L/np.sin(np.pi/L))<1e-10
    def cost(beta):
        return wa[0]-w[0]+(log(sum(np.exp(-beta*(w-w[0]))))-log(sum(np.exp(-beta*(wa-wa[0])))))/beta
    return [wa[0]-w[0],stiffness,cost(2),cost(8),cost(32)]
print('type L N energy_gap D cost_2 cost_8 cost_32 (energies in hopping units)')
for L in [5,6,8,10,12]:
    for N in [1,L//2]:
        for Q in [True,False]:
            print('Q' if Q else 'D',L,N,*['%.8f'%x for x in ed(L,N,Q)])
