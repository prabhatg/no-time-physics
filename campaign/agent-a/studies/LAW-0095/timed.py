"""Direct RK propagation in the physical channel basis. No use of stationary answers."""
import numpy as np, ctypes as ct, sys,json
from scipy.linalg import expm
from design import cases
lib=ct.CDLL('./motion.so')
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.propagate.argtypes=[ct.c_int]*3+[ct.c_double,arr,arr,arr,ct.c_int,ct.c_int,arr,arr]
lib.propagate.restype=None
def synth(c,x):
    name,s,r,ds,dr,a,b,guide,mode,orient=c
    if guide=='none':
        X=np.exp(-ds**2*(x+s)**2+1j*a*x)
        Y=np.exp(-dr**2*(x+r)**2+1j*b*x)
        X[(x>0)|(x< -66)]=0
        Y[(x>0)|(x< -66)]=0
        return np.outer(Y,X)[None,:,:]/(np.linalg.norm(Y)*np.linalg.norm(X))
    def wave(g,w,d):
        k=np.fft.fftfreq(8192)*2*np.pi
        e=-np.cos(k)
        z=np.exp(1j*np.arccos(-e/2))
        weights={'A':[.1,.1,.8],'B':[.425,.475,.1]}
        sigma=(.64 if g=='R' else .25)/e
        if g!='R':
            for t,q in zip([.2,.5,.8],weights[g]):
                sigma+=q/2*(1/(e-t)+1/(e+t))
        u=(1+sigma/z)/(1+sigma*z)
        E=np.exp(-((k-np.pi/2)/(2*w))**2+1j*k*d)
        E*=np.sqrt(len(k))/np.linalg.norm(E)
        A=np.stack([np.fft.ifft(E*u**j)[x] for j in range(3)])
        A[:,(x>0)|(x< -66)]=0
        return A*(1j)**(-x)
    left=wave('B' if guide=='swap' else guide,.18,s)
    right=wave('R',.24,r)
    z=np.array([np.outer(right[j],left[i]) for i,j in [(0,0),(0,2),(1,1),(2,2)]])/2
    if guide=='swap':z=z[[0,2,1,3]].transpose(0,2,1)
    return z
def run(c,H,B,dt,limit):
    N=2*(H+B)
    x=np.arange(1-N//2,1+N//2)
    W=np.zeros(N)
    W[-B:]=.75*(np.arange(1,B+1)/B)**2
    W[:B]=W[-B:][::-1]
    U=np.zeros((2,5,5))
    U[0,1,0]=U[1,2,0]=np.arctan(3.)
    U[0,4,2]=U[1,3,1]=np.arctan(2.)
    U=expm(U-U.swapaxes(1,2))
    if c[-2]=='commute':U[1]=U[0]
    if c[-2]=='exchange':U=U[::-1].copy()
    z=synth(c,x)
    m=len(z)
    late=np.zeros((4,5,4))
    first=late.copy()
    residual=np.zeros(5)
    for y in [z.real,z.imag]:
        if np.linalg.norm(y)<1e-13:continue
        psi=np.zeros((m,5,N,N))
        psi[:,0]=y
        total=np.zeros_like(late)
        early=np.zeros_like(late)
        lib.propagate(N,B,round(limit/dt),dt,psi,W,U,m,int(c[-2]=='defect'),total,early)
        late+=total
        first+=early
        residual+=(psi**2).sum(axis=(0,2,3))
    if m==1:
        for w in (first,late):
            for j in range(5):
                p=w[:,j,0].copy()
                v=np.ones(4)/2
                if j>=3:
                    theta=np.pi/6*(1 if j==3 else -1)
                    v[1:3]=[np.cos(theta+0.)/2+np.sin(theta)/2,np.cos(theta)/2-np.sin(theta)/2]
                w[:,j,:]=p[:,None]*v[None,:]**2
    return [round(float(np.linalg.norm(z)**2),12),late.round(12).tolist(),residual.round(12).tolist(),first.round(12).tolist()]
if __name__=='__main__':
    i,H,B,div,limit=map(int,sys.argv[1:])
    v=run(cases[i],H,B,1/div,limit)
    print(i,div,'admit,integrated,remaining',v[0],np.sum(v[1]),sum(v[2]),flush=True)
    json.dump(v,open('t_%02d_%d_%d_%d.json'%(i,H,div,limit),'w'))
