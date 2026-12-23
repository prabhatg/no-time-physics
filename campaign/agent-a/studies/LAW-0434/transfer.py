"""Two-mode partial exchange and parity-controlled adversary."""
import numpy as np
from math import pi,sin,cos,exp,log,ceil
from scipy.linalg import expm
S=np.eye(4)[[0,2,1,3]]
V=np.eye(2)
for t in (0,pi/4,pi/2):
    U=expm(-1j*t*S)
    vals=[]
    for i in range(2):
        out=U@np.kron(V[i],V[0]);p=abs(out)**2
        vals.append(p[1]+p[3])
    print('swap angle/pi %.2f clicks %.9f %.9f'%(t/pi,*vals))
    assert np.max(abs(np.array(vals)-[0,sin(t)**2]))<1e-12
# Finite ring under simultaneous cyclic translations.
# Basis vacuum, one excitation and one on-site pair per site.
N=19;L=7
I=np.eye(1+2*N)
def shift(k,h):
    W=I.copy()
    W[1:N+1,1:N+1]=np.roll(np.eye(N),k,axis=0)
    W[N+1:,N+1:]=np.roll(np.eye(N),h,axis=0)
    return W
W=shift(0,L);T=shift(1,1)
H=np.diag([0]+[1]*N+[2]*N)
assert np.all(W.T@W==I) and np.all(W@T==T@W) and np.all(W@H==H@W)
assert np.all(W[:,:N+1]==I[:,:N+1])
print('ring',N,'odd tests',N,'pair shift',L,'click without and with bypass',I[N+1+L,N+1],W[N+1+L,N+1])
# Vacuum and a single conserved quantum in two independent modes.
# Rabi transfer of a bit at a pinned contact needs no translation symmetry.
print('perfect transfer on pinned pair %.12f'%sin(pi/2)**2)
n=2995
print('ideal triggers',n,'size 0 power %.9f'%(1-.999**n))
from scipy.stats import binom
# Count all misses. An independently specified total baseline miss of .01.
k=int(binom.isf(.01,n,.01))+1
print('baseline .01 cut',k,'size %.9f power %.9f'%(binom.sf(k-1,n,.01),binom.sf(k-1,n,1-.99*.999)))
print('matched null loss',1-.99*.999)
# Complex coherent inputs |alpha> to a beam splitter
# give |g alpha>|sqrt(1-g^2) alpha>. No postselection.
for j in [1,2,8,32,128]:
    print('coherent gain .99',j,'fixed diameter %.9f'%(4*(1-.99**j)))
