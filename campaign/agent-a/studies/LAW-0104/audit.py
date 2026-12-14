import numpy as np
from gauge import *
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from itertools import combinations

def wave(tag):
    return np.loadtxt(tag+'.csv',delimiter=',',skiprows=1).reshape(29,2,-1)
def pair(y):
    return abs(y[:,0,4:9]-y[:,1,4:9]).max(0)
for tag in ['wave3_0','wave5_0','wave5_1','fine','speed0.5','speed2']:
    y=wave(tag)
    print(tag,'peaks A B Zfar loop M',pair(y))
    drift=abs(y[:,:,2:4]-y[0,:,2:4]).max(0)
    print('drift',drift.max(0),'parity',abs(y[:,:,-1]).max())
    assert max(abs(y[:,:,2]-1).max(),drift.max(),abs(y[:,:,-1]).max())<1e-8
    for i in range(2):
        p=y[:,i,9]
        peaks=[k for k in range(1,28) if p[k]>.6 and p[k]>max(p[k-1],p[k+1])]
        pts=[(a,b) for a,b in combinations(peaks,2) if min(p[a:b])<.4]
        print('sign, peaks t, valid pairs, largest conditional split A B far',y[0,i,1],np.array(peaks)*.5,len(pts),
              np.max([abs(y[a,i,10:13]-y[b,i,10:13]) for a,b in pts],0) if pts else '-')
    if tag=='fine':
        err=abs(y-wave('wave5_0')).max()
        print('refinement',err)
        assert err<1e-8
print('speed: late Zfar max across rescalings',abs(wave('speed0.5')[14:,:,6]-wave('speed2')[14:,:,6]).max())

def raw_check(sector):
    # Order 4 electric bits, 4 neutral bits, 4 matter bits. No Gauss elimination in Hraw.
    g=[-1 if sector and v in (0,2) else 1 for v in range(4)]
    s=np.arange(4096)
    f=np.arange(256)
    stars=[5,9,6,10]
    def z(s,m):return np.array([1-2*(int(j)&m).bit_count().__mod__(2) for j in s])
    lift=f.copy()
    for i,m in enumerate(stars):lift+=((1-g[i]*z(f,m))//2)<<(8+i)
    valid=np.ones(4096,bool)
    for i,m in enumerate(stars):valid&=z(s,m+(1<<(8+i)))==g[i]
    assert np.array_equal(np.sort(lift),np.where(valid)[0])
    def X(mask):return coo_matrix((np.ones(len(s)),(s^mask,s)),shape=(4096,4096)).tocsr()
    raw=-31*X(15)
    D=np.zeros(len(s))
    for i,(a,b) in enumerate([(0,1),(2,3),(0,2),(1,3)]):
        raw+=(29+7*i%13)*X((1<<i)+(1<<(8+a))+(1<<(8+b)))
        D+=(16+3*i%9)*z(s,1<<i)-(23+5*i%11)*z(s,1<<(8+i))
    for i,m in enumerate([1,2,1,2]):
        raw+=[43,57,33,62][i]*X(16<<i)
        D+=z(s,16<<i)*([18,27,16,0][i]+[32,39,34,9][i]*z(s,m))
    raw.setdiag(D)
    leak=raw[~valid,:][:,lift]
    assert not np.any(leak.data)
    H=raw[lift,:][:,lift].toarray()/100
    reduced=np.zeros((256,256))
    for (x,t),w in ladder(1,sector)[0].items():reduced[f,f^x]+=z(f,t)*w/100
    assert abs(H-reduced).max()<1.e-12
    # Bare gauge generators project to g times identity.
    for i,m in enumerate(stars):assert np.all(z(lift,m+(1<<(8+i)))==g[i])
    print('raw dimension, sector, columns, max error',len(s),sector,len(lift),abs(H-reduced).max())
    return H
raw_check(1)
H=raw_check(0)
lam,U=eigh(H)
def evolve(v,E,t):return (np.exp(-1j*np.outer(t,E))*(U.T@v))@U.T
y=wave('wave1_0')
f=np.arange(256)
for i,sign in enumerate([1,-1]):
    v=np.zeros(256,complex)
    v[[0,16,32,48]]=1/np.sqrt(8)
    v[[4,20,36,52]]=1j*sign/np.sqrt(8)
    a=evolve(v,lam,y[:,i,0])
    def x(m):return (a.conj()*a[:,f^m]).sum(1).real
    def z(m):return abs(a)**2@(1-2*((f&m)>0))
    obs=np.stack([x(16),x(32),z(2),x(15),.33*x(64)+.16*z(64),.5*(1+z(128))],1)
    err=abs(obs-y[:,i,4:10]).max()
    print('raw comparison',err)
    assert err<1e-9

# Gap of the infinitesimal evolution projected onto a zero environment.
a=[0,16];c=H[a,a].mean()
t=np.array([-1.e-5,0,1.e-5,.4,1,2])
v=np.zeros(256,complex);v[a]=[2**-.5,1j*2**-.5]
for law in ['linear','square']:
    signals=[]
    for Q in [0,1]:
        E=lam+Q
        if law=='square':E=E+.01*(E-c)**2
        y=evolve(v,E,t)
        r=abs(y)**2@(1-2*((f&16)>0))
        signals.append(r)
        print('spectator',law,Q,'dZA/dt', (r[2]-r[0])/2.e-5,'ZA',r[3:])
    a,b=signals
    ratio=(b[2]-b[0])/(a[2]-a[0])
    assert abs(ratio-(1 if law=='linear' else 1.02))<1e-8
    print('derivative ratio and peak change',ratio,abs(a-b).max())
