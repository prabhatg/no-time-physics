"""Dressing for fixed harmonic toron, cubic periodic lattice, deterministic mode sums."""
import numpy as np
from math import pi,sqrt,exp
alpha=1/137.035999206
def kernels(L):
    v=np.arange(L)/L
    w=(2*np.sin(pi*v))**2
    y=w[None,:]+w[:,None]
    g=[]; j=[]; p=[]
    for i,x in enumerate(w):
        d=x+y
        if i==0:d[0,0]=np.inf
        g.append((y/d**1.5).sum())
        j.append((y/d**2).sum())
        p.append((1/d).sum())
    g=np.array(g)/L**3
    j=np.array(j)/L**3
    p=np.array(p)/L**3
    assert abs(sum(j)-2*sum(p)/3)<1e-12
    assert abs(sum(p*(1-np.cos(2*pi*v)))-(1-L**-3)/6)<1.e-12
    print('L',L,'G0 %.9f pair/L2 %.9f'%(sum(p),sum(p*(1-(-1.)**np.arange(L)))))
    for m in [1,8]:
        S=(m*np.sinc(m*v)/np.sinc(v))**2
        G=g@S
        J=j@S
        # Independent open-string check via real-space link covariance.
        r=np.fft.fft(g).real
        assert abs(G-sum(r[abs(i-j)] for i in range(m) for j in range(m)))<1e-11
        assert G<m**2 and J<=m**2*13/16
        Z=exp(-pi*alpha*G)
        C=J/G
        A=6*(1+Z)*C+sqrt(3)*pi*m*Z
        B=36*(1-Z*Z)*C
        D=32*pi*alpha*J/Z
        print('m',m,'G %.9f J %.9f Z %.9f curvature %.9f A %.8f B %.8f D %.8f'%(G,J,Z,m*m*Z,A,B,D))
        # Synthetic finite-difference sensitivity at one small t/c.
        x=1.e-5
        h=2*pi/L
        assert A*x<1
        if L>=64:
            b=B*x/((1-A*x)*2*Z*(1-np.cos(m*h)))
            print('h %.8f finite-difference relative error bound %.9g lattice factor %.9f'%(h,b,np.sinc(m/L)**2))
for L in [16,32,64,128,256]:
    kernels(L)
print('gauge toron check')
# Open and closed shifts on three bounded integer links, H has arbitrary diagonal cost
# and uniform translations. Adding a spatially constant phase is a unitary conjugation.
N=3
n=np.arange(-1,2)
s=np.diag(np.ones(N-1),-1)
t=np.eye(N)
T=sum(np.kron(np.kron(s if i==0 else t,s if i==1 else t),s if i==2 else t) for i in range(3))
f=np.array(np.meshgrid(n,n,n,indexing='ij')).reshape(3,-1)
U=np.diag(.4*(f**2).sum(0)+((f-np.roll(f,1,axis=0))**2).sum(0))
for phase in (.31,1.77,-1.29):
    T1=np.exp(1j*phase/3)*T
    D=np.diag(np.exp(1j*phase/3*f.sum(0)))
    assert np.linalg.norm(D@(U-T-T.T)@D.conj().T-(U-T1-T1.conj().T))<1e-12
print('all checks passed')

