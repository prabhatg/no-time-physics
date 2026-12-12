"""Stationary approximation using free outgoing modes and the full Hermitian resolvent."""
from apparatus import rows,axes,prepare
import numpy as np,sys
from scipy.fft import fft2
def run(row,n,terms,flat):
    name,M,s,r,d,e,dx,dy,mode=row
    x,k=axes(n)
    a,b=1+1/M,1/1.15+1/M
    c=a+b+.45
    h=a+b+.75
    free=a*(1-np.cos(k))[:,None]+b*(1-np.cos(k))[None,:]
    angle=np.arccos((free-c)/h)
    target=np.exp(-1j*angle)
    start=prepare(row,n)
    result=[]
    for i in range(2):
        for j in range(3):
            kick=(i*.21*((x>=1)&(x<=12)))[:,None]+([0,.135,.246][j]*((x>=1)&(x<=10)))[None,:]
            if mode==2:
                kick+=.22*i*j*((x>=3)&(x<=9))[:,None]*((x>=2)&(x<=8))[None,:]
            cut=n//2+4
            sl=slice(n//2+2,n//2+9)
            z=fft2(start,norm='ortho')
            if i+j==0:
                result.append(z);continue
            curr=start.copy();prev=np.zeros_like(start)
            power=np.ones_like(start)
            aux=np.zeros_like(start)
            for t in range(terms):
                V=kick*curr
                if mode and i and j:
                    V[cut,sl]+=a*curr[cut+1,sl]
                    V[cut+1,sl]+=a*curr[cut,sl]
                weight=1 if t<=flat else .5+.5*np.cos(np.pi*(t-flat)/(terms-flat))
                aux+=(weight*(2 if t else 1))*power*fft2(V,norm='ortho')
                power*=target
                g=V-.45*curr-.5*a*(np.roll(curr,1,0)+np.roll(curr,-1,0))-.5*b*(np.roll(curr,1,1)+np.roll(curr,-1,1))
                prev,curr=curr,((2 if t else 1)/h)*g-prev
            result.append(z-1j*aux/(h*np.sin(angle)))
    return np.stack(result)/np.sqrt(6)
def record(P):
    n=P.shape[1]
    x,k=axes(n)
    l=(k>0)&(k<np.pi)
    W=np.sum(abs(P)**2,axis=0)
    D=P[:,l][:,:,l].reshape(6,-1)
    return (D@D.conj().T,np.array([W[p][:,q].sum() for p in [~l,l] for q in [~l,l]]),
            np.array([-k@W.sum(axis=1),-k@W.sum(axis=0)]))
if __name__=='__main__':
    idx,n,terms,flat=map(int,sys.argv[1:])
    p=run(rows[idx],n,terms,flat)
    rho,flags,J=record(p)
    # only raw outgoing amplitudes are temporary, keep the joint spectrum of normal modes
    np.savez('sp_%d_%d_%d.npz'%(idx,n,terms),rho=rho,flags=flags,J=J,power=np.sum(abs(p)**2,axis=0))
