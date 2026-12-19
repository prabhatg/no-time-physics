"""Exploratory third-band and Ricci readout checks."""
import numpy as np
from fractions import Fraction as Q
def band(M):return Q(1,6)+Q(1,3*M*M)
for M in (3,6,9):
    a=band(M)
    x=a**2;y=Q(41,3)**2*(a-Q(209,1107))**2
    print('mass band',M,'threshold',a,'powers',x,y)
    assert (x==y)==(M!=9)
# In each local frame a freely falling compass sums its three relative
# acceleration gradients with the minus sign to obtain R_ab u^a u^b.
eta=np.diag([-1.,1.,1.,1.])
rng=np.random.default_rng(32908)
def reconstruct(v):
    e=np.eye(4);gamma=(1-v**2)**(-.5)
    velocities=np.array([e[0]]+[gamma*(e[0]+s*v*o) for o in e[1:] for s in [-1,1]])
    assert np.max(abs(((velocities@eta)*velocities).sum(1)+1))<1e-12
    w=np.r_[-(3+v*v)/v**2,np.full(6,1/(2*v**2*gamma**2))]
    assert abs((velocities.T*w)@velocities-eta).max()<1e-12
    B=rng.normal(size=(100,4,4));A=B+B.transpose(0,2,1)
    read=np.einsum('ui,nij,uj->nu',velocities,A,velocities)
    truth=np.trace(A@eta,axis1=1,axis2=2)
    assert np.max(abs(read@w-truth))<1e-10
    print('speed independent noise amplification',v,np.linalg.norm(w))
for v in (.2,.6,.8):reconstruct(v)
# Distinct local positive gains cancel in the triangle statistic.
g=np.array([.91,1.05,.8])
C2=384*g*np.roll(g,-1)
C3=6144*g.prod()
assert abs(C3/np.sqrt(np.prod(C2))-np.sqrt(2/3))<1e-12
