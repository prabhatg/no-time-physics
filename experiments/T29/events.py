"""Position-space coin collisions, rail shifts and actual Ramsey mixing in the detector basis."""
import numpy as np
from shared import N,X,FRONTS

def initial(coins,config):
    states=[]
    for (c,s),k in zip(coins.values(),(config.kA,config.kB)):
        coin=np.array([[c,-1j*s],[-1j*s,c]])
        U=np.diag([np.exp(-1j*k),np.exp(1j*k)])@coin
        val,vec=np.linalg.eig(U)
        j=np.argmin(val.imag)
        spin=vec[:,j]*np.exp(-1j*np.angle(vec[0,j]))
        psi=np.exp(1j*k*X-.25*(X/config.W)**2)[:,None]*spin
        states.append(psi/np.linalg.norm(psi)/np.sqrt(2))
    return np.array(states)


def evolve(coins,config):
    states=initial(coins,config)
    mats=[np.array([[c,-1j*s],[-1j*s,c]]) for c,s in coins.values()]
    for n in range(FRONTS[-1]+1):
        if n%4==0:
            yield n,states
        if n!=FRONTS[-1]:
            for j,mat in enumerate(mats):
                out=states[j]@mat.T
                states[j,:,0]=np.roll(out[:,0],1)
                states[j,:,1]=np.roll(out[:,1],-1)


def analyzer(a,b,tagged):
    if tagged:
        # Explicit orthogonal records for the two branches, summed only after the local mixer.
        a=np.stack((a,np.zeros_like(a)),axis=0)
        b=np.stack((np.zeros_like(b),b),axis=0)
    pA=np.vdot(a,a).real;pB=np.vdot(b,b).real;m=pA+pB
    probs=[np.linalg.norm((a+phase*b)/np.sqrt(2))**2 for phase in (1,-1,1j,-1j)]
    re,im=probs[0]-probs[1],probs[3]-probs[2]
    bright=m>=1e-12
    z=complex(re,im)/m if bright else complex(np.nan,np.nan)
    return dict(mass=m,pA=pA,pB=pB,raw_re=re,raw_im=im,F_re=z.real,F_im=z.imag,visibility=abs(z),
                Xplus=probs[0],Xminus=probs[1],Yplus=probs[2],Yminus=probs[3],outside=1-m)
