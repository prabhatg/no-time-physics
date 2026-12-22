"""A restricted analytic family of upper-right columns, real coefficient per word."""
from model import *
from math import asin,atan,hypot
from loop import MP
from itertools import product
for k in [2,0,1]:
    r=build(high,k)
    Y,B,t=r['Y'],r['B'],r['t']
    ix=[(k+1)%3,(k+2)%3]
    A=np.diag(high[[0,3,5]]**2)
    R=Y@Y.T
    a,v=[norm(T[np.ix_(ix,ix)],2) for T in (A,R)]
    assert a+v<1
    for l in range(1,8):
        for word in product('AR',repeat=l):
            j=word.count('A')
            m=l-j
            W=np.eye(3)
            for ch in word:W=W@(A if ch=='A' else R)
            I=(B@np.linalg.solve(Y,W@Y@B.conj())).imag
            if j:assert abs(I)<=j*(1+m)*a**(j-1)*v**m*abs(r['slope'])*(1+1e-8)+1e-18
            else:assert abs(I)<1e-14
    cap=(1-a+v)/(1-a-v)**3
    rho=norm(A,2)+norm(R,2)
    assert rho<1
    eps=M/MP
    real=eps*t*t*np.linalg.cond(Y)/(1-rho)
    assert real<1
    # Alternative: allow separate amplitudes on the two scalar paths.
    indiv=eps*abs((B@np.linalg.solve(Y,R@Y@B.real)).imag)
    print('k, a v series factor, determinant disk, maximum angle cap, single R real-path phase at linear order',
          k+1,fmt(a,v,cap,real,atan(eps*cap*abs(r['slope'])/(1-real)),indiv))
