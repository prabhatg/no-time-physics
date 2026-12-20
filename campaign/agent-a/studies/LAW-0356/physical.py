"""Independent stress and radiation checks, x0=ct, c=L=d=A=1."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

# A discrete compact profile. Paired unit masses in direction i.
shape=(12,)*4
P=np.zeros(shape)
P[3:6,5,5,5]=[.25,1.,.25]
V=[(np.roll(P,2,i)+np.roll(P,-2,i))/2 for i in (1,2,3)]
load=np.zeros((4,4)+shape)
for i in (1,2,3):load[i,i]=P-sum(V)/3

def D(F,i):
    assert not np.any(np.take(F,-1,axis=i))
    return F-np.roll(F,1,i)

def divergence(H):
    return np.stack([sum(D(H[i,j],i) for i in range(4)) for j in range(4)])

Q=divergence(load)
assert abs(load.sum(axis=(2,3,4,5))).max()<1.e-11
assert abs(Q).max()>.1 and abs(D(Q[1],0)-D(Q[0],1)).max()>.1
print('separated load integrated zero, max divergence and curl',abs(Q).max(),abs(D(Q[1],0)-D(Q[0],1)).max())
Y=np.zeros_like(load)
for i in (1,2,3):
    v=V[i-1]/3
    Y[0,0]+=D(D(v,i),i)
    Y[i,0]=Y[0,i]=-D(D(v,i),0)
    Y[i,i]=D(D(v,0),0)
for b in (-1,0,1):
    S=b*Y
    assert abs(divergence(S)).max()<1.e-11
    assert abs(S.sum(axis=(2,3,4,5))).max()<1.e-11
    assert abs(S[0,0].sum(axis=(1,2,3))).max()<1.e-11
for i,k in [(0,6),(1,8)]:
    clipped=Y.copy()
    clip=[slice(None)]*6
    clip[2+i]=slice(k,None)
    clipped[tuple(clip)]=0
    res=abs(divergence(clipped)).max()
    assert res>.01
    print('full conservation passes, truncated axis residual',i,'%.7g'%res)

R=.25
T=2.
def f(t):return (1-(t/T)**2)**6
def fpp(t):
    s=(t/T)**2
    return -12*(1-s)**4*(1-11*s)/(T*T)
def radial(r):return (1-(r/R)**2)**4*r*r
def direct(w,n,wgt,d,N):
    # At each emission time t, observe at retarded coordinate t-n.x.
    g,b=leggauss(N)
    t=T*g
    r=R*(g+1)/2
    rw=radial(r)*b
    rw/=rw.sum()
    z=rw[:,None,None]*(b[None,:,None]/2)*(T*b*fpp(t))[None,None,:]
    lag=t[None,None,:]-r[:,None,None]*g[None,:,None]
    return sum(c*np.sum(z*np.cos(w*(lag-h*d*v)))/6 for c,v in zip(wgt,n) for h in [-1,1])

def formula(w,n,wgt,d):
    integ=lambda g,l,h:quad(g,l,h,epsabs=1.e-13,epsrel=1.e-13)[0]
    wave=integ(lambda t: f(t)*math.cos(w*t),-T,T)
    prof=integ(lambda r: radial(r)*np.sinc(w*r/np.pi),0,R)/integ(radial,0,R)
    return -w*w*wave*prof*sum(c*math.cos(w*d*v) for v,c in zip(n,wgt))/3

a=2**-.5
dirs=[('axial',[0,0,1],[1,-1,0]),('oblique',[a,a,0],[.5,.5,-1]),
      ('body',[3**-.5]*3,[1/3,1/3,-2/3])]
print('omega d, oblique Fourier plus divided by 2G A L^2/(c^5 r d) for coefficients -1 0 +1')
for w in [.5,1.,2.]:
    for lab,n,c in dirs:
        for d in (0,1):
            z=formula(w,n,c,d)
            for N in (20,32):
                assert abs(direct(w,n,c,d,N)-z)<1e-9
            if lab=='oblique' and d==1:
                assert z>0
                print(w,'%.9g 0 %.9g'%(-z,z))
            else:assert abs(z)<1e-11
print('axial, body diagonal, zero offset nulls passed')
