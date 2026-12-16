import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigh
from scipy.interpolate import CubicSpline
pi=np.pi
MP=np.sqrt(8*np.log(2)/3/(2*pi))
GeV=MP/1.22089e19
m=.00051099895069*GeV
Z=4*pi*137.036
alpha=1/137.036
U=.126280761715
light=[(m,1),(206.7682830*m,1),(3477.23*m,1)]+[(l*GeV,w/3) for l,w in [(.35,4),(.35,1),(.35,1),(1.5,4),(4.8,1),(173,4)]]
rows=[(r,2*w,-2*w/3) for r,w in light]+[(8.292849387e14*GeV,36,0),(1.1645666498e18*GeV,104,-2/3)]
from scipy.special import kv
from functools import lru_cache
@lru_cache(None)
def measure(N):
    x,w=roots_legendre(240)
    ts=[];ws=[]
    for mass,c,d in rows:
        a=4*mass**2
        H=np.arccosh(np.sqrt(U/a))
        y=(x+1)*H/2
        v=np.tanh(y)**2
        ts.extend(a*np.cosh(y)**2)
        ws.extend(H*w*v*(c+d*v)/Z)
    assert abs(sum(ws)-.99)<1e-8
    # Orthogonal projection of multiplication by t for t dnu.
    t=np.array(ts);s=t*np.array(ws)
    Q=np.polynomial.chebyshev.chebvander(2*t/U-1,N-1)*np.sqrt(s[:,None])
    V=np.linalg.qr(Q)[0]
    eig,M=eigh(V.T@(t[:,None]*V))
    return list(zip(eig,sum(s)*M[0]**2))

def factor(q,N):
    # rotate to positive Bessel argument only where Re(1/q^2)>0
    x,w=roots_legendre(3*N)
    out=np.zeros_like(q)
    far=abs(q)>14
    assert np.all(abs(np.angle(q[far]))<pi/4)
    for large in (False,True):
        mask=far==large
        y=q[mask]
        if not len(y):continue
        if large:
            z=24*(x+1)
            b=z**2
            wt=24*w*4/np.sqrt(pi)*b*kv(1,z)
            for j in range(0,len(y),1024):
                v=(b/y[j:j+1024,None])**2
                outvals=np.sum(wt*np.exp(-v)*(4-12*v+4*v*v),axis=1)/y[j:j+1024]
                if j==0:res=np.empty_like(y)
                res[j:j+1024]=outvals
        else:
            u=(1.4*(x+1))**2
            v=u**2
            wt=1.4*w*4/np.sqrt(pi)*np.sqrt(u)*np.exp(-v)*(4-12*v+4*v*v)
            res=np.empty_like(y)
            for j in range(0,len(y),1024):
                z=np.sqrt(y[j:j+1024,None]*u)
                res[j:j+1024]=(wt*z*kv(1,z)).sum(axis=1)
        out[mask]=res
    return out
def d(z,N):
    assert z.real.min()>0
    f=factor(z/np.sqrt(4.67328653325*pi/24),N)
    return np.stack([1/z]+[1/(z*(.01+sum(w/(z+t*g) for t,w in measure(N)))) for g in [1,f]])
def loop(D,h,L,N):
    c=np.sqrt((1+D/4+h)/2)
    b2=(1+D/4-h)/2
    assert 2*c*L-L**2-D/4>0 and L<.5
    a,w=roots_legendre(N)
    # x>=0 and y>=0 by reflection
    R=((1+a)/(1-a))[:,None,None]
    T=pi/4*(a+1)[None,:,None]
    v=((a+1)/2)[None,None,:]
    X=R*np.cos(T)-1j*L
    Y=R*np.sin(T)*v
    K=R**2-2j*L*X+L**2
    A=K+2j*c*X-D/4
    assert A.real.min()>0
    ab=A*np.sqrt(A*A+4*b2*(R*np.sin(T))**2*(1-v*v))
    val=((K+4j*c*X-4*h+D/4)**2-D*Y**2+2*A*(K+4+3*D/4))/ab
    def ph(z):return d(z+.25,N)-d(z+16,N)
    g=ph(K+D/4+D**.5*Y)*ph(K+D/4-D**.5*Y)
    return ((val*g).real*np.sin(T)**2*R**3*(2*w/(1-a)**2)[:,None,None]*w[None,:,None]*w[None,None,:]).sum(axis=(1,2,3))
if __name__=='__main__':
 for D in [0,.25]:
    for N,L in [(16,.25),(26,.25),(36,.25),(36,.32)]:
        ans=2*loop(D,0,L,N)
        print('D N shift Maxwell continuum compensated',D,N,L,*['%.7g'%v for v in ans],flush=True)
