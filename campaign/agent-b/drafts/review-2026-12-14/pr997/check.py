import numpy as np
from scipy.optimize import fsolve
# B's own test of the L+2 rule for L=2: 1/G(z)=d0+d1(z+h/z)+d2(z^2+h^2/z^2), with sum_k d_k = 1
def dist(d1,d2,h,N=4096):
    d0=1-d1*(1+h)-d2*(1+h*h)
    z=np.exp(2j*np.pi*np.arange(N)/N)
    G=1/(d0+d1*(z+h/z)+d2*(z**2+h**2/z**2))
    P=np.real(np.fft.fft(G))/N   # P(j) at index j mod N
    return P,d0
def resid(P): return np.array([P[np.arange(len(P))%4==r].sum() for r in range(4)])
d1,d2,h=-0.30,0.06,0.55
P,d0=dist(d1,d2,h)
J=np.where(np.arange(len(P))<len(P)//2,np.arange(len(P)),np.arange(len(P))-len(P))
print("true d0,d1,d2,h:",d0,d1,d2,h,"; min P",P.min(),"sum",P.sum(),"P(J)=h^j P(-J) check:",P[3]/P[-3],h**3)
p=resid(P); print("mod-4 probabilities:",p)
tail=P[np.abs(J)>=4].sum(); print("P(|J|>=4) true:",tail)
def eqs(x):
    a1,a2,hh=x; q,_=dist(a1,a2,hh,1024); r=resid(q); return r[1:]-p[1:]
sol=fsolve(eqs,[-0.2,0.03,0.4]); Q,_=dist(*sol)
print("reconstructed d1,d2,h:",sol," tail:",Q[np.abs(J)>=4].sum() if len(Q)==len(P) else None)
for guess in ([-0.5,0.1,0.8],[-0.1,0.01,0.2],[-0.35,0.08,0.6]):
    s=fsolve(eqs,guess); print("  from",guess,"->",np.round(s,8), "res",np.abs(eqs(s)).max())
