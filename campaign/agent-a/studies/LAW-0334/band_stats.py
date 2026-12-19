"""Read band.dat, check one order against direct complex projection and tabulate."""
import numpy as np
from scipy.stats import t
from scipy.linalg import eigh,null_space
from band import stratum,pair,scores
rows=np.loadtxt('band.dat')
assert rows.shape==(216,24) and np.isfinite(rows).all()
def group(n,L,z,ref=0):
    a=rows[(rows[:,0]==n)&(rows[:,2]==L)&(rows[:,3]==z)&(rows[:,4]==ref)]
    assert list(a[:,1])==list(range(6))
    return a
# Alternate direct diagonalization of iΔ including both frequency signs.
n=256
U=stratum(0,1,n)[np.random.default_rng([33413,0,n]).permutation(n)]
A=pair(np.vstack([U,stratum(0,2,n)])).astype(float)
d,H=eigh(.5j*(A-A.T),driver='evd')
for z in (1,1.4):
    e=z*n/(4*np.pi*16)
    k=d>=2*e
    W=(H[:n,k]*d[k])@H[:n,k].conj().T
    J=2*W.imag
    y,U2=eigh(1j*J)
    V=U2[:,y>=e]
    B=np.column_stack([V.real,V.imag])*np.sqrt(2.)
    P=B@null_space(B.sum(0,keepdims=True))
    L=np.linalg.cholesky(P.T@W.real@P);I=np.linalg.inv(L)
    M=I@(P.T@J@P)@I.T
    s,Z=eigh(.5j*(M-M.T))
    m=abs(s)>1e-8
    f=np.zeros_like(s)
    f[m]=np.sign(s[m])*np.log1p(1/np.maximum(1/abs(s[m])-.5,1e-10))
    G=L@((Z*(-1j*f))@Z.conj().T).real@I
    alt=scores(U.mean(1),(U[:,0]-U[:,1])/2,(P,G,None,None,[]))
    np.testing.assert_allclose(alt,group(256,2,z,1)[0,13:],atol=1e-7,rtol=1e-7)
print('Direct iDelta and Cholesky check passed')
def show(label,a):
    print(label,'mean',*np.round(np.mean(a,axis=0),6),'half95',*np.round(a.std(axis=0,ddof=1)*t.ppf(.975,5)/np.sqrt(6),6))
for n in [256,512,1024]:
    show(('rank errors',n),group(n,2,1)[:,5:8])
    for L in [2,3,4]:
        for z in [1,1.4]:
            show((n,L,z),group(n,L,z)[:,13:])
for z in [1,1.4]:
    a=group(1024,4,z)
    show(('oracle',z),group(1024,4,z,1)[:,13:])
    for desc,src in [('paired density',group(256,4,z)),('paired exterior',group(1024,2,z)),('rank cost',group(1024,4,z,1))]:
        show((desc,z),(a-src)[:,[21,23]])
