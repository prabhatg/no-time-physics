"""SJ split-host moment with region and domain varied separately."""
import numpy as np
from scipy.special import k0
from scipy.linalg import solve_triangular
from math import pi
def trial(n,m,rng):
    u=np.sort(rng.random(n));v=rng.random(n)
    C=np.triu(v[:,None]<v,1).astype(float)
    K=solve_triangular(np.eye(n)+m*m/(2*n)*C,.5*C)
    D=K-K.T
    e,Q=np.linalg.eigh(D.T@D)
    W=(Q*np.sqrt(e.clip(0)))@Q.T/2
    x=(u-v)/np.sqrt(2);t=(u+v-1)/np.sqrt(2)
    idx=np.flatnonzero((abs(t)<.35)&(abs(x)<.25))
    th=t[idx];w=np.exp(-.5*((th/.13)**2+(x[idx]/.09)**2))
    w/=sum(w)
    # Convention W_ij has positive imaginary part for i before j.
    M=W[np.ix_(idx,idx)]+.5j*D[np.ix_(idx,idx)]
    K=2*M**2
    assert np.linalg.eigvalsh(K.real)[0]>-1e-9
    vals=[]
    for om in [18.,28.,40.]:
        v=w*np.exp(-1j*om*th)
        a,b=[(v.conj()@L@v).real for L in [K,K.T]]
        assert min(a,b)>-1e-11
        vals.extend([a,b,(a-b)/(a+b)])
    return vals
rng=np.random.default_rng(32807)
A=np.array([trial(1200,8,rng) for _ in range(8)])
print('plus minus response/noise at 18 28 40')
print('mean',*A.mean(0))
print('SE',*A.std(0,ddof=1)/np.sqrt(len(A)))
np.savetxt('fdt.dat',A,fmt='%.14g')
# A single travelling electromagnetic mode. Stress components proportional
# to null k_mu k_nu, in units with mean squared electric field one.
for beta in [1.,3.,10.]:
    n=1/np.expm1(beta)
    plus=2*(1+n)**2;minus=2*n**2
    var=plus+minus+4*n*(1+n)
    assert abs((plus-minus)/(plus+minus)-np.tanh(beta))<1e-12
    k=np.r_[1.,1.,0.,0.]
    T=np.outer(k,k)
    assert np.trace(np.diag([-1,1,1,1])@T)==0
    print('EM beta variance dissipation/noise',beta,var,(plus-minus)/(plus+minus))
