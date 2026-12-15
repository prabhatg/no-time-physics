"""Unit spacing. Densities per L^2 T unless explicitly stated."""
from math import pi, log, cosh, cos, asinh
import numpy as np
from scipy.special import exp1
m=.1
A=8*asinh(m/2)
b=1/(cosh(A)-1)
print('face beta %.9f bulk conditional inverse alpha %.8f'%(b,4*pi*b))

def planar(L):
    k=np.arange(L)*2*pi/L
    d=4*np.sin(k/2)**2
    return d[:,None]+d[None,:]

def plate(W,L):
    p=planar(L)
    q=2*np.arcsinh(np.sqrt(p)/2)
    g=np.full(p.shape,1-1/W)
    nz=p>0
    g[nz]=np.sinh((W-1)*q[nz])/np.sinh(W*q[nz])
    for k in [0.,p[1,0],8.]:
        H=(2+k)*np.eye(W-1)
        H-=np.eye(W-1,k=1)+np.eye(W-1,k=-1)
        v=np.linalg.inv(H)[0]
        assert abs(v[0]-g.flat[np.argmin(abs(p-k))])<1e-12
        assert abs(k*v.sum()+v[0]+v[-1]-1)<1e-12
    print('plate W %d L %d first dG %.8f self %.8f opposite Ghalf %.5e'%
          (W,L,p[1,0]*g[1,0],g.mean()/(2*b),np.fft.ifft2(g).real[L//2,0]))
    for T in [12, np.inf]:
        diag=np.zeros_like(p)
        for n in range(W):
            uv=(1 if n==0 else 2)*cos(pi*n/(2*W))**2/W
            d=p+4*np.sin(pi*n/(2*W))**2
            E=2*np.arcsinh(np.sqrt(d[nz])/2)
            diag[nz]+=uv*(p[nz]/d[nz])*np.sinh(E)/(2*np.tanh(T*E/2))
        for kind,h in [('site',diag)]:
            for r in [1,4,16]:
                a=r*b*h[nz]/(4*pi)
                D=r*np.exp(-a).sum()/L**2
                C=-.5*r*exp1(a).sum()/L**2
                print(kind,T,r,'rD %.8f rC %.8f vector %.8f'%(D,C,2+12*C))
for W in [2,3,8]:
    for L in [4,6,16,64,128]: plate(W,L)

def bounds(W):
    faces=6*W-3
    # Normalized Haar, unit Grassmann measure and face integral 1/[2(cosh A-cos phi)].
    low=faces*log(2/b)-2*(W-1)*log((4+m)**2+4)
    high=faces*log(2*(cosh(A)+1))-4*(W-1)*log(1+m-cos(pi/W))
    return low,high

def photon(W,d):
    h=2*np.arcsinh(np.sqrt(d[d>0])/2)
    logdet=np.log(np.sinh(W*h)/np.sinh(h))
    direct=sum(np.log(d[d>0]+4*np.sin(n*pi/(2*W))**2) for n in range(1,W))
    assert np.max(abs(logdet-direct))<1e-12
    return (logdet.sum()+1.5*log(W))/d.size

def sea(W,L,T):
    if W==1:return 0.
    k=np.arange(L)*2*pi/L
    t=(np.arange(T)+.5)*2*pi/T
    y,z,u=np.meshgrid(k,k,t,indexing='ij')
    B=(4+m-np.cos(y)-np.cos(z)-np.cos(u)).ravel()
    S=np.sqrt(np.sin(y)**2+np.sin(z)**2+np.sin(u)**2).ravel()
    D=np.zeros((len(B),2*W-2,2*W-2),complex)
    for j in range(0,2*W-2,2):
        D[:,j,j]=D[:,j+1,j+1]=B
        D[:,j,j+1]=D[:,j+1,j]=1j*S
        if j:
            D[:,j,j-2]=D[:,j-1,j+1]=-1
    sign,val=np.linalg.slogdet(D)
    assert np.max(abs(sign-1))<1e-12
    if W==2:assert np.max(abs(val-np.log(B**2+S**2)))<1e-12
    if W==3:assert np.max(abs(val-np.log((B**2+S**2)**2+S**2)))<1e-12
    return -2*val.mean()
for L,T in [(4,12),(6,12),(16,12),(16,32),(32,32),(48,48)]:
    d=planar(L)[:,:,None]+4*np.sin(pi*np.arange(T)/T)**2
    P=np.array([photon(w,d) for w in range(1,5)])
    F=np.array([sea(w,L,T) for w in range(1,5)])
    for W,(a,c) in enumerate(zip(np.diff(P,n=2),np.diff(F,n=2)),2):
        h=1.5*log(1-W**-2)/d.size
        low,high=bounds(W)
        lo=bounds(W-1)[0]+bounds(W+1)[0]-2*high
        hi=bounds(W-1)[1]+bounds(W+1)[1]-2*low
        print('W L T',W,L,T,'P %.9f zero %.9f sea %.9f sum %.9f compact [%.5f,%.5f]'%(a,h,c,a+c,lo,hi))
