"""Integer link histories and a phased auxiliary four-site rotor. Energies in Delta."""
from itertools import product,permutations
from fractions import Fraction as F
from collections import Counter
from math import sqrt,pi,cos,hypot
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
import numpy as np
def path(seq):
    Q=[0]*4
    d=[]
    for j in seq:
        Q[j]+=1
        Q[(j+1)%4]-=1
        d.append(F(sum(k*k for k in Q),2))
    assert d[-1]==0
    return tuple(d[:-1])
C=Counter(path(seq) for seq in permutations(range(4)))
amp=sum(F(C[k],k[0]*k[1]*k[2]) for k in C)
print('two histories multiplicity',C[(1,1,1)],C[(1,2,1)],'one orientation amplitude',amp)
assert amp==20
def aux(cut,q):
    basis=[v for v in product(range(-cut,cut+1),repeat=4) if sum(v)==q]
    ids={v:i for i,v in enumerate(basis)}
    edges=[]
    for i,v in enumerate(basis):
        for j in range(4):
            t=list(v)
            t[j]+=1
            t[(j+1)%4]-=1
            if tuple(t) in ids:edges.append((ids[tuple(t)],i))
    x,y=np.array(edges).T
    N=len(ids)
    J=coo_matrix((np.ones(len(edges)),(x,y)),shape=(N,N)).tocsr()
    H=coo_matrix((np.sum(np.array(basis)**2,axis=1)/2,(np.arange(N),np.arange(N))),shape=J.shape).tocsr()
    def ground(g,phi):
        U=np.exp(1j*phi/4)*J
        M=H-g*(U+U.conj().T)
        w,v=eigsh(M,k=1,which='SA',tol=1.e-13,v0=np.ones(N,dtype=complex))
        assert np.linalg.norm(M@v-v*w)<1e-10
        return w[0]
    return ground
for cut in [2,3,4]:
    E,F1=aux(cut,0),aux(cut,1)
    for g in [.01,.025,.05,.1]:
        v0,v1,v2=[E(g,f) for f in (0,pi/2,pi)]
        assert abs(v1-E(g,-pi/2))<2e-12
        K=(v2-v0)/2
        harmonic=(2*v1-v0-v2)/4
        gap=F1(g,0)-v0
        hop=(F1(g,pi/2)-v1-gap)/(2*(1-cos(pi/8)))
        print('cut',cut,'g',g,'gap %.8f Keff/K %.6f even/g4 %.5f hop/g %.7f'%(gap,K/(40*g**4),harmonic/g**4,hop/g))
# Inertial and clock ratios
ae=.000548579909067
mrb=86.9091805291
recoil=4.59135925890e-9
h=6.62607015e-34/1.602176634e-19
c=299792458.
alpha=1/137.035999206
E=511003.1
ref=h*c*c/(recoil*mrb/ae)
Y=ref/E
Yps=h*1233607216.4e6/E/(3*alpha*alpha/16)
print('inertial eV %.6f eta %.9f err %.9f Ps proxy %.9f'%(ref,Y,Y*3.2/E,Yps))
for r in (.01,.025,.05):
    M=.5-6*r
    K=40*r**4
    u=(4*pi*alpha)**2*K
    v=4*pi*alpha*K
    eta=v*v/(2*r*M)
    print('r',r,'K %.9g u %.9g photon %.9g eta %.9g band/M %.9g switching %.6g'%(K,u,v,eta,2*sqrt(3)*v/M,K/(2*r)))
    print('required bare hopping suppression factor %.8g required K multiplier %.7f'%(eta/Y,sqrt(Y/eta)))
print('stress eta %.9g'%(eta*10**2*10*2))
for x,y,f,e in [(.12,.11,21.6,.4),(.064,.075,2.9,.1)]:
    print('Hubbard implied U/h Hz %.4f freq-only SE %.4f'%(f/(80*(x*y)**2),e/(80*(x*y)**2)))
print('measured rate ratio %.6f SE %.6f same-U prediction %.6f'%(21.6/2.9,21.6/2.9*hypot(.4/21.6,.1/2.9),(.12*.11/(.064*.075))**2))
# Same local electrostatic lattice Green function and transverse dispersion
for L in [32,64,128]:
    s=(2*np.sin(pi*np.arange(L)/L))**2
    l=s[:,None,None]+s[None,:,None]+s[None,None,:]
    l[0,0,0]=np.inf
    G=np.fft.ifftn(1/l).real[:,0,0]
    assert abs(6*(G[0]-G[1])-(1-L**-3))<1e-12
    print('box',L,'G0 %.8f V1/u %.8f potential ratio %.8f phase ratio %.8f'%(G[0],G[0]-G[1],(G[0]-G[2])/(G[0]-G[1]),sqrt(s[2]/s[1])))
print('simulator K(.05)/K(.025) leading',16,'endpoint leading',2)
