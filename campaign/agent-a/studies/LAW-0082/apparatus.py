"""Forward simulation. No Fourier identities or prediction code."""
import numpy as np
from design import env,phases,probability
def initial(f,x,mode,dtype):
    weights=env(f,x,mode)
    return np.array([np.sqrt(p)*np.array(weights)*np.exp(1j*a*np.arange(len(weights)))
                     for a,p in phases(f,x,mode)],dtype=dtype)
def rotate(state,axis,f,x,mode,g):
    # Last axis is the carrier. Each 2x2 acts on exactly one energy shell.
    out=state.copy()
    a=np.moveaxis(state,axis,-2)
    b=np.moveaxis(out,axis,-2)
    for n in range(g,a.shape[-2]):
        q=probability(f,x,mode,g,n)
        theta=np.arcsin(np.sqrt(q))
        c,s=np.cos(theta),np.sin(theta)
        b[...,n,0]=c*a[...,n,0]-s*a[...,n-g,1]
        b[...,n-g,1]=s*a[...,n,0]+c*a[...,n-g,1]
    return out
def calibrate(f,x,mode,g):
    N=5+x
    states=np.zeros((N,N,2),complex)
    states[:,:,0]=np.eye(N)
    out=rotate(states,1,f,x,mode,g)
    return np.sum(abs(out[:,:,1])**2,axis=1)
def experiment(case,count=4,dtype=np.complex128):
    f,x,y,mode=case
    X,Y=[initial(f,r,mode,dtype) for r in (x,y)]
    start=np.einsum('ia,jb->ijab',X,Y).reshape(-1,X.shape[1],Y.shape[1])
    angles=np.exp(2j*np.pi*np.arange(count)/count).astype(dtype)
    a,b=np.indices(start.shape[-2:])
    E=a+b
    energy=float(np.sum(abs(start)**2*E))
    residual=abs(float(np.sum(abs(start)**2))-1)
    def scan(inputs,g,sign):
        nonlocal residual
        w=np.zeros((*inputs.shape,2),dtype)
        w[...,0]=inputs
        def audit(v):
            nonlocal residual
            # Sum over charge sectors for each path prefix, including all mixture states.
            target=np.sum(abs(inputs)**2*E,axis=(-3,-2,-1))
            measured=np.sum(abs(v)**2*(E[...,None]+np.array([0,g])),axis=(-4,-3,-2,-1))
            residual=max(residual,float(np.max(abs(measured-target))))
        w=rotate(w,-3,f,x,mode,g)
        audit(w)
        w=np.repeat(w[None],count,axis=0)
        w[...,1]*=sign*angles.reshape((count,)+(1,)*(w.ndim-2))
        out=rotate(w,-2,f,y,mode,g)
        audit(out)
        return out
    first=scan(start,1,1)
    # Axes of joint frequencies: first phase, second phase, final a,b,k,l.
    seq=np.stack([np.sum(abs(scan(first[...,k],1,1))**2,axis=2).swapaxes(0,1)
                  for k in [0,1]],axis=-2)
    probs=[np.sum(abs(t)**2,axis=1) for t in [first,scan(start,2,1),scan(start,2,-1)]]
    k,l=np.indices((2,2))
    for p,gain in [(seq,E[:,:,None,None]+k+l)]+[(p,E[...,None]+np.array([0,g])) for p,g in zip(probs,[1,2,2])]:
        axes=tuple(range(-gain.ndim,0))
        residual=max(residual,float(np.max(abs(np.sum(p,axis=axes)-1))),
                     float(np.max(abs(np.sum(p*gain,axis=axes)-energy))))
    return probs,seq,energy,residual
