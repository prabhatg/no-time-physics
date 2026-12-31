"""Wilson transverse kernel, original 4D finite-q test and reduced 3D integral."""
from math import pi, asinh, log
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.special import roots_legendre

def grid(n):
    x,w=roots_legendre(n)
    return (1+x)/2,w/2

def reduced(m,n,q):
    # Zone octant split into three sectors by largest angle.
    # The average over y labels equals the sector average.
    u,w=grid(n)
    top=asinh(pi/m)
    total=np.zeros(4)
    for a,b in zip(u,w):
        k=m*np.sinh(top*a)
        j=k*u[:,None]
        d,e=2*np.sin(k/2)**2,2*np.sin(j/2)**2
        x,y=d*(2-d),e*(2-e)
        z=y.T
        a1=m+d+e+e.T
        A=1+a1
        B=x+y+z
        s2=(a1*a1+B)*((A+1)**2+B)/(4*A*A)
        h=1+(a1*a1+B)/(2*A)
        p=(a1*(A+1)-B)/(2*A)
        L=(((1-d)*p-x)**2+((1-e)*p-y)**2+((1-e.T)*p-z)**2+2*B)/3
        K=L*h/(2*A*A*s2**2.5)
        t2=4*np.sin(q/2)**2
        M=K*t2/(1+t2/(4*s2))
        # Quartic spatial coefficient at zero frequency for the axial kernel.
        T=K*(-1/12-1/(4*s2))
        W=3/pi**3*k*k*top*m*np.cosh(top*a)*b*w[:,None]*w[None,:]
        total+=np.array([(K*W).sum(),(M*W).sum(),(T*W).sum(),W.sum()])
    assert abs(total[-1]-1)<1e-9
    return total[:3]

def direct(m,n,q):
    # Direct 4D current kernel at finite q and its diamagnetic contact.
    a,w=grid(n)
    th=pi*a*a
    w=2*a*w
    v=1-np.cos(th)
    y=v[:,None,None]
    z=v[None,:,None]
    l=v[None,None,:]
    A=1+m+y+z+l
    C=1-y
    Y=y*(2-y)
    B=Y+z*(2-z)+l*(2-l)
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    T=0
    for t,b in zip(th,w):
        p,r=t+q/2,t-q/2
        M=A-np.cos(t)
        R=M*M+np.sin(t)**2+B
        mp=A-np.cos(p)
        mr=A-np.cos(r)
        rp=mp*mp+np.sin(p)**2+B
        rr=mr*mr+np.sin(r)**2+B
        N=(2*Y-1)*mp*mr+2*Y*C*(mp+mr)-B-np.sin(p)*np.sin(r)+2*C*C*Y
        T+=4*b*np.sum(W*(N/(rp*rr)-(C*M-Y)/R))
    return T
if __name__=='__main__':
    print('m   K   4piK   finite_log_remainder   Pi(.37)   axial_q4')
    for m in [np.expm1(.000510999/1.22089e19),1e-8,.1,.3,1.,8.,16.,40.]:
        n=112 if m<1.e-7 else 48
        a=reduced(m,n,.37)
        k,q,t=reduced(m,n+32,.37)
        assert np.max(abs(a/[k,q,t]-1))<1e-8
        print('%.9g %.11g %.11g %.11g %.10g %.11g'%(m,k,4*pi*k,k+log(m)/(6*pi*pi),q,t))
        if .099<m<=8:
            N=48 if m<.2 else 32
            v1=direct(m,N,.37)
            v2=direct(m,N+12,.37)
            print('4D',N,'%.11g %d %.11g'%(v1,N+12,v2))
            assert abs(v2-q)<2e-9 and abs(v2-v1)<2e-8

# Reflection via complementary spin projectors. Actual Wilson matrices.
I=np.eye(2)
Z=np.diag([1,-1])
X0=np.array([[0,1],[1,0]])
Y0=np.array([[0,-1j],[1j,0]])
gamma=[np.kron(Z,I),np.kron(X0,X0),np.kron(X0,Y0),np.kron(X0,Z)]
P=[(np.eye(4)-g)/2 for g in gamma]
def half(m,rng,twist=0.):
    shape=(2,4,4,4)
    n=np.prod(shape)
    mat=np.zeros((n,n,4,4),complex)
    ap=np.arange(n).reshape(shape)
    for axis in range(4):
        tgt=np.roll(ap,-1,axis=axis)
        b=(tgt<ap)
        U=np.ones(shape,dtype=complex) if rng is None else np.exp(2j*pi*rng.random(shape))
        U[b]*=0. if axis==0 else -np.exp(1j*twist)
        mat[ap,tgt]-=U[...,None,None]*P[axis]
        mat[tgt,ap]-=U.conj()[...,None,None]*(np.eye(4)-P[axis])
    return mat.transpose(0,2,1,3).reshape(4*n,4*n)+(4+m)*np.eye(4*n)

S=np.repeat([-1,1],256)
g=np.tile(np.diag(gamma[0]),128)
ix=np.flatnonzero(g==-S)
iy=np.flatnonzero(g==S)
C=np.diag(np.where(g==-S,-S,0))
D=np.diag(np.where(g==S,-S,0))
def reflect(A):return A.conj().T*(g[:,None]*g[None,:])
def ld(A):
    z,v=np.linalg.slogdet(A)
    assert abs(z-1)<1.e-9
    return v
def full(A,B):
    return ld(np.block([[A,C],[D,B]]))
if __name__=='__main__':
    assert abs(np.trace(P[0]@P[1]@(np.eye(4)-P[0])@(np.eye(4)-P[1]))+.5)<1.e-10
    print("reflection tests, one-loop AP determinant log losses")
    rng=np.random.default_rng(506)
    for m in [.001,.3,8.]:
        A0=half(m,None)
        ref=full(A0,reflect(A0))
        tw=half(m,None,.8)
        loss=ref-full(tw,reflect(tw))
        assert loss>1.e-8
        gains=[]
        for i in range(2):
            A,B=half(m,rng),half(m,rng)
            vals=[full(A,B),full(A,reflect(A)),full(reflect(B),B)]
            assert max(vals)<ref
            G=np.linalg.inv(A)[np.ix_(iy,ix)]
            H=np.linalg.inv(reflect(B))[np.ix_(iy,ix)]
            M=np.eye(len(ix))+G@H.conj().T
            assert abs(vals[0]-ld(A)-ld(B)-ld(M))<1.e-8
            gains.append(sum(vals[1:])/2-vals[0])
        print('m %.4g flat-twist %.7g minimum reflection gain %.8g'%(m,loss,min(gains)))
        assert min(gains)>1.e-8
    print('K m40 times (m+4)^4 %.8g'%(k*44**4))
    ratio=4*pi*104/24**3
    mass=np.expm1(.000510999/1.22089e19)
    total=4*pi*(reduced(mass,128,.37)[0]+3*reduced(8+3*mass,48,.37)[0])
    print('heavy contribution bound n>=3 %.10g total n=4 %.12g'%(ratio,total))
