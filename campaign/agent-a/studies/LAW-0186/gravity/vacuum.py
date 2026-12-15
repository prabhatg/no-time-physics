"""Small interacting check. Restrict gauge integration to one fluctuating link."""
from itertools import permutations,combinations
import numpy as np
from scipy.special import logsumexp
from current import m,h
L=2;V=L**4;I=np.eye(V)
def restricted(n,im):
    z,w=np.polynomial.legendre.leggauss(n)
    angles=np.zeros((4,n)+4*(L,))
    angles[0,:,0,0,0,0]=np.pi*z
    S=np.zeros(n)
    def step(F,i):return np.roll(F,-1,i+1)
    def lap(F,i):return 2*F-step(F,i)-np.roll(F,1,i+1)
    def total(A):return A.reshape(n,-1).sum(1)
    for i,j in combinations(range(4),2):
        F=angles[i]+step(angles[j],i)-step(angles[i],j)-angles[j]
        S+=total(1-np.cos(F))
        if im:
            k,l=set(range(4))-{i,j}
            s=np.sin(F)
            S+=total(s*(-(lap(s,k)+lap(s,l))/12+lap(lap(s,k),l)/48))/2
    T=[]
    for i,u in enumerate(angles):
        M=np.exp(1j*u.reshape(n,V,1))*np.roll(I.reshape((L,)*4+(V,)),-1,i).reshape(V,V)
        T.append(2*I-M-M.conj().transpose(0,2,1))
    if im:
        A=[I-t/6 for t in T]
        K=6*h*(I-sum(a@b@c@d for a,b,c,d in permutations(A))/24)
    else: K=h*sum(T)
    lam=np.linalg.eigvalsh(K)
    assert lam.min()>-1e-12
    def score(beta,t=m*m,c=0):
        lw=np.log(w/2)-beta*S-np.log(lam+t).sum(1)-V*c
        f=-logsumexp(lw)/V
        d=np.exp(lw+V*f)
        return np.array([f,d@S/V,d@(1/(lam+t)).mean(1)])
    out=[]
    for b in [2.,4.,8.]:
        x=score(b)
        assert np.max(abs(score(b,c=.125)-x-[.125,0,0]))<1e-11
        d=1e-6
        assert abs((score(b+d)-score(b-d))[0]/(2*d)-x[1])<1e-7
        assert abs((score(b,m*m+d)-score(b,m*m-d))[0]/(2*d)-x[2])<1e-7
        out.append(x)
    return np.array(out)
for im in [False,True]:
    x=restricted(256,im)
    assert np.max(abs(x-restricted(384,im)))<1e-9
    print('improved',im,'beta f df/dbeta df/dm2 shift+.125 passed')
    for b,line in zip([2,4,8],x):print(b,*('%.8f'%v for v in line))
