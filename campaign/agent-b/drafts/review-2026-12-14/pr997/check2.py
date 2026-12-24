import numpy as np
from scipy.optimize import fsolve
from scipy.stats import unitary_group
q=np.array([-1,0,1]); A=0.5; eps=np.array([1.0,1.0,1.0])
r=np.exp(-eps)*np.exp(-A*q)  # common bias: r_i = r0 exp(-A q_i)
r=r/ (r.max()*1.25)
U=unitary_group.rvs(3,random_state=7); S=U@U.T  # reciprocal (symmetric) unitary
N=4096; z=np.exp(2j*np.pi*np.arange(N)/N)
G=np.array([np.linalg.det(np.eye(3)-np.diag(r))/np.linalg.det(np.eye(3)-S.conj().T@np.diag(zz**q)@S@np.diag(zz**(-q.astype(float)))@np.diag(r)) for zz in z])
P=np.real(np.fft.fft(G))/N; J=np.where(np.arange(N)<N//2,np.arange(N),np.arange(N)-N)
print("min P %.2e sum %.12f"%(P.min(),P.sum()))
D=1/G; c=np.fft.fft(D)/N; print("1/G harmonics |c_k| k=0..4:",np.round(np.abs(c[:5]),10)," k=-1,-2:",np.round(np.abs(c[[-1,-2]]),10))
h=np.real(c[-1]/c[1]); print("h = d_-1/d_1 =",h," d_-2/d_2 =",np.real(c[-2]/c[2]), "h^2 =",h*h)
p=np.array([P[J%4==k].sum() for k in range(4)]); print("mod-4 probs:",p); tail=P[np.abs(J)>=4].sum(); print("true tail:",tail)
def model(x,n=N):
    d1,d2,hh=x; d0=1-d1*(1+hh)-d2*(1+hh*hh)
    zz=np.exp(2j*np.pi*np.arange(n)/n); g=1/(d0+d1*(zz+hh/zz)+d2*(zz**2+hh**2/zz**2)); return np.real(np.fft.fft(g))/n
def eqs(x):
    Q=model(x,1024); JJ=np.where(np.arange(1024)<512,np.arange(1024),np.arange(1024)-1024); return np.array([Q[JJ%4==k].sum() for k in (1,2,3)])-p[1:]
s=fsolve(eqs,[np.real(c[1])*1.1,np.real(c[2])*0.9,h*0.9]); Q=model(s)
print("reconstructed d1,d2,h:",s," true:",np.real(c[1]),np.real(c[2]),h); print("reconstructed tail:",Q[np.abs(J)>=4].sum())
