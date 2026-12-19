"""Post-score/implementation cross-check of the generalized eigenproblem on one host."""
from modular import *
n=1000
rng=np.random.default_rng(33221)
u=np.sort(rng.uniform(-1,1,n));v=rng.uniform(-1,1,n)
B=np.tril(v[:,None]>v,-1).astype(float)*.5
D=B.T-B
s,U=modes(D,n)
mask=np.maximum(abs(u),abs(v))<.5
ent,P,G,b,res=restrict(D,s,U,mask,1)
l,V=eigh(1j*D)
keep=l>np.sqrt(n)/(4*pi)
W=(V[mask][:,keep]*l[keep])@V[mask][:,keep].T.conj()
e,R=eigh(W-W.conj())
cut=abs(e)>np.sqrt(mask.sum())/(4*pi)
Q=R[:,cut]
roots=np.linalg.eigvals((Q.conj().T@W@Q)/e[cut,None])
assert np.max(abs(roots.imag))<1e-8
q=roots.real
S=xlogy(q,abs(q)).sum()
print('entropy whitened vs generalized',ent,S)
assert abs(ent-S)<1.e-7
Y=P@G@P.T
print('projector residual',np.linalg.norm(P@P.T-Q@Q.T.conj()))
assert np.linalg.norm(P@P.T-Q@Q.T.conj())<1e-7
print('G residual',res)
