"""Normalizable finite packets on a uniform periodic real-space lattice."""
import numpy as np
from scipy.special import jv
from common import spectrum


def initial(n,width):
    k=2*np.pi*np.fft.fftfreq(n)
    ak=spectrum(k,width)*np.exp(-1j*k*(n//2-384))
    ak/=np.linalg.norm(ak)
    state=np.zeros((n,3),complex)
    state[:,0]=np.fft.ifft(ak,norm="ortho")
    return state


def propagate(n,word,width,t,extra=0):
    psi=initial(n,width)
    origin=n//2
    contact=np.array([origin+i for i,s in enumerate(word) if s!="."])
    channel=np.array([1 if s=="A" else 2 for s in word if s!="."])
    g=np.where(channel==1,2/3,1.)
    # The matrix spectrum lies in [-3,3]: ||hopping||<=2, ||onsite||<=1.
    def scaled(v):
        out=-np.roll(v,1,axis=0)-np.roll(v,-1,axis=0)
        out[contact,0]+=g*v[contact,channel]
        out[contact,channel]+=g*v[contact,0]
        return out/3
    z=3*t
    order=int(np.ceil(z+14*np.cbrt(z)+30))+extra
    index=np.arange(order+1)
    coeff=2*(-1j)**(index%4)*jv(index,z)
    coeff[0]/=2
    prev=psi
    nxt=scaled(psi)
    ans=coeff[0]*prev+coeff[1]*nxt
    for c in coeff[2:]:
        prev,nxt=nxt,2*scaled(nxt)-prev
        ans+=c*nxt
    x=np.arange(n)-origin
    masks={"R":x< -32,"T":x>len(word)-1+32}
    matrices={}
    for port,mask in masks.items():
        chunk=ans[mask]
        matrices[port]=chunk.T@chunk.conj()
    remaining=np.linalg.norm(ans[~(masks["R"]|masks["T"])])**2
    boundary=np.linalg.norm(ans[(x< -n//2+32)|(x>=n//2-32)])**2
    initial_overlap=np.linalg.norm(psi[x>=-32])**2
    return matrices,dict(N=n,time=t,order=order,norm=np.linalg.norm(ans)**2,middle=remaining,
                        boundary_64sites=boundary,initial_mass_at_or_right_of_minus32=initial_overlap)
