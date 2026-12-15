import numpy as np
from scipy.special import j0
from scipy.integrate import quad
# Wall separation W, or circumference W for twisted light. Unit link spacing.
def potential(n,W):
    k=4*np.sin(np.pi*np.arange(n)/n)**2
    d=k[:,None]+k
    z=2*np.arcsinh(np.sqrt(d)/2)
    if W:
        for i,j in [(0,0),(1,2),(n//2,1)]:
            twist=np.mean(1/(d[i,j]+4*np.sin(np.pi*(np.arange(W)+.5)/W)**2))
            D=np.diag(np.full(W-1,d[i,j]+2))-np.eye(W-1,k=1)-np.eye(W-1,k=-1)
            assert abs(twist-np.linalg.inv(D)[W//2-1,W//2-1])<1e-11
        z[0,0]=1
        p=np.tanh(W*z/2)/(2*np.sinh(z));p[0,0]=W/4
    else:
        z[0,0]=1;p=1/(2*np.sinh(z));p[0,0]=0
    return np.fft.ifft2(p).real
print('n W force from r to r+1 in continuum units, r=1,2,4,8,16,32')
r=np.array([1,2,4,8,16,32])
for n in [512,1024]:
    for W in [2,4,8,32,128,0]:
        p=potential(n,W)
        print(n,W,*('%.8g'%x for x in 4*np.pi*r*(r+1)*(p[r,0]-p[r+1,0])))
# At matched speed, infinite plane has an exactly solvable retarded comparator.
K=54.93/(4*np.pi)
for q in [.5,1.,2.]:
    D=2*K+1/8
    for s in [.5,1.,2.]:
        a=quad(lambda t:np.exp(-s*t)*j0(q*t)/D,0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
        assert abs(a-1/(D*np.hypot(s,q)))<1e-10
    print('q R(t=1) bare and matched',q,'%.10g %.10g'%(j0(q)/(2*K),j0(q)/D))
