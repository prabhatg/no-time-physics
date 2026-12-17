import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigh
from scipy.special import erfc, gamma, digamma, factorial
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
    # q = sqrt(24/pi)*eps^2 Q, u = U r^2/eps^2.
    out=np.zeros_like(q)
    far=abs(q)>16
    assert np.all(abs(np.angle(q[far]))<pi/4)
    a=.25
    y=q[~far]
    if len(y):
        j=np.arange(1,41,dtype=float)
        cj=gamma((j+1)/2)/np.sqrt(pi)/4**j/factorial(j-1)/factorial(j)
        bj=digamma((j+1)/2)/2-digamma(j)-digamma(j+1)-np.log(4)
        tj=a**(j+2)
        mj=2/(1-a*a)*(1-tj)/(j+2)
        bj-=1/(j+2)+tj*np.log(a)/(1-tj)
        w=cj*mj
        l=np.log(y)
        out[~far]=1+y*(np.polyval(w[::-1],y)*l+np.polyval((w*bj)[::-1],y))
    y=q[far]
    if len(y):
        x,w=roots_legendre(3*N)
        z=24*(x+1)
        b=z*z
        wt=24*w*2*b*kv(1,z)
        res=np.empty_like(y)
        for j in range(0,len(y),1024):
            v=b/y[j:j+1024,None]
            density=4/np.sqrt(pi)/(1-a*a)*(np.exp(-v*v)-a*np.exp(-(v/a)**2)
                    -np.sqrt(pi)*v*(erfc(v)-erfc(v/a)))
            res[j:j+1024]=np.sum(wt*density,axis=1)/y[j:j+1024]
        out[far]=res
    return out
def d(z,N):
    assert z.real.min()>U
    fs=[factor(z*np.sqrt(24/pi)*eps**2,N) for eps in (1,.5,.25)]
    return np.stack([1/z]+[1/(z*(.01+sum(w/(z+t*g) for t,w in measure(N)))) for g in [1]+fs])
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
    target=[33.71121,111506.7] if D==0 else [32.93616,113329.1]
    trials=[]
    for N,L in [(16,.25),(26,.25),(36,.25),(36,.32)]:
        ans=2*loop(D,0,L,N)
        print('D N shift Maxwell continuum eps=1,1/2,1/4',D,N,L,*['%.9g'%v for v in ans],flush=True)
        trials.append(ans)
        assert np.all(abs(ans[:2]/target-1)<.001)
    assert np.all(abs(np.array(trials[-3:])/trials[-1]-1)<.001)
    print('excess %', *['%.7g'%(100*(v/ans[1]-1)) for v in ans[2:]])
