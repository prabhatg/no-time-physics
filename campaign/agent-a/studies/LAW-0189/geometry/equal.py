"""Parent equal-constituent-momentum protocol, free ideal energies."""
import numpy as np
from wave import energy,photon,vec,shat,h,m,vertex,z
def rates(k,N):
    ep=2*energy(k,N)
    e0=2*energy(np.zeros(3),N)
    p=np.linalg.norm(k)
    v=np.sqrt(ep**2-e0**2)/(2*p)
    return np.array([v,photon(k,N)/p,photon(2*k,N)/(2*p),ep,e0])
print('L ray equal/min ratio Pair-v photon-leg-v photon-total-v pair/leg pair/total dlogEpair dlogE0 dlogvPair dlogPhotonLeg dlogPhotonTotal')
for L in [4,6,8,16,32,64]:
    for ray in [[1,0,0],[1,1,0]]:
        k=2*np.pi*np.array(ray)/L
        a=2*np.pi*vec((L,)*3)/L
        E=np.min(energy(a)+energy(2*k-a))
        x=rates(k,1.)
        d=(rates(k,1.00001)-rates(k,.99999))/(.00002*x)
        assert abs(d[3]-4*np.tanh(x[3]/4)/x[3])<1e-8
        assert abs(d[4]-4*np.tanh(x[4]/4)/x[4])<1e-8
        # Exact minimal on-shell reversal form factor, before pole normalization.
        u,v=vertex(k[None,:],-k[None,:],0.)
        y=4*np.sin(k[0]/2)**2
        assert abs((u-v*z(k))[0]-(2*m*m+ray[1]*h*y*y/3))<1e-10
        print(L,''.join(map(str,ray)),*('%.7f'%a for a in [x[3]/E,*x[:3],x[0]/x[1],x[0]/x[2],d[3],d[4],*d[:3]]))
