"""Two absorbing instruments on transfer-band controls."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as solve, expm
from scipy.integrate import quad
import z3
from functools import lru_cache
I=np.eye(2)
X=np.array([[0,1],[1,0.]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1])
D=np.diag([0.,1])
@lru_cache(None)
def table(W,L):
    n=W-1
    y,z=np.meshgrid(np.arange(L)*2*np.pi/L,np.arange(L)*2*np.pi/L,indexing='ij')
    d=4*(np.sin(y/2)**2+np.sin(z/2)**2)
    T=np.eye(n,k=1)
    F=np.kron(T,I)
    B=(2.1+d[...,None,None]/2)*np.eye(2*n)-(F+F.T)/2
    C=np.kron((T-T.T)/2,X)+1j*(np.sin(y)[...,None,None]*np.kron(np.eye(n),Y)+np.sin(z)[...,None,None]*np.kron(np.eye(n),Z))
    J=np.linalg.inv(B)
    Q=np.concatenate([np.concatenate([J,-J@C],axis=-1),np.concatenate([C@J,B-C@J@C],axis=-1)],axis=-2)
    ev=np.log(np.linalg.eigvalsh(Q))
    assert np.max(abs(ev+ev[...,::-1]))<1e-11
    E=ev[...,2*n]
    G=np.linalg.inv((2+d[...,None,None])*np.eye(n)-T-T.T)[...,0,0]
    if n==1:
        s=np.sin(y)**2+np.sin(z)**2
        assert np.max(abs(np.arccosh((1+(2.1+d/2)**2+s)/(4.2+d))-E))<1e-10
    return y,z,d/d.sum(),E,2*np.arcsinh(np.sqrt(d)/2),np.fft.ifft2(G).real
def race(g,w,U=0,meter=1,bias=0):
    A,B=np.kron(D,I),np.kron(I,D)
    H=(g*np.kron(X,I)+w*np.kron(I,X))/2+U*A@B+bias*np.eye(4)
    Ls=np.array([.4*A,.4*B,.08*np.eye(4)])*meter
    K=-1j*H-Ls.sum(axis=0)/2
    rho=np.diag([1.,0,0,0])
    R=solve(K,-rho)
    P=np.trace(Ls@R,axis1=-1,axis2=-2).real
    assert abs(P.sum()-1)<1e-10 and min(P)>-1e-10
    return P
def distance(W,L,i,v):
    y,z,p,*H=table(W,L)
    E=H[i]
    a,b=np.mgrid[:L,:L]
    a=np.minimum(a,L-a)
    b=np.minimum(b,L-b)
    _,group=np.unique((L*np.minimum(a,b)+np.maximum(a,b)).ravel(),return_inverse=True)
    def sums(x):return np.bincount(group,x.ravel())[1:]
    m=sums(p)
    assert np.max(sums(p*E**2)/m-(sums(p*E)/m)**2)<1e-11
    r=np.sqrt(m)
    s=sums(p*np.cos(y*v[0]+z*v[1]))/r
    assert abs(s@r)<1e-10 and s@s<1+1e-10
    K=-1j*np.diag(sums(p*E)/m)-.2*np.outer(r,r)
    def hits(l):
        A=K-l/2*np.eye(len(m))
        R=solve(A,-.4*np.outer(r,r).astype(complex))
        # K symmetric, real s,r. This integrated receiver state works by reciprocity.
        P=(s@R@s).real
        assert 0<P<1
        if L==8:
            f=lambda t:.4*abs(r@expm(t*K)@s)**2*np.exp(-l*t)
            val=quad(f,0,400,epsabs=1.e-11,limit=500)[0]
            assert abs(val-P)<1.e-9
        return P
    u,h=hits(.08),hits(.16)
    return u,h,np.log(u/h)/.08
if __name__=='__main__':
    print('race W L g w and P(carrier, photon, loss)')
    mx=0
    with open('race.tsv','w') as f:
        print('W L model carrier photon loss'.replace(' ','\t'),file=f)
        for W in (2,3):
            for L in (4,6):
                _,_,_,Ec,Ep,_=table(W,L)
                g,w=[E[2,0]-E[1,0] for E in (Ec,Ep)]
                p=race(g,w)
                q=race(g,w,1)
                mx=max(mx,np.max(abs(q-p)))
                print(W,L,'%.9f %.9f'%(g,w))
                for key,a in [('base',p),('rival',q),('slow',race(.9*g,.9*w,meter=.9)),('fixed',race(.9*g,.9*w)),('potential',race(g,w,bias=.04)),('null',race(0,0))]:
                    if key in ('slow','potential'):assert np.max(abs(a-p))<1e-9
                    print(key,*('%.9f'%u for u in a))
                    print(W,L,key,*('%.12f'%u for u in a),sep='\t',file=f)
        print('max rival shift %.8f passes'%mx,mx>.001)
    print('L8 direct check')
    for i in (0,1):print(i,'%.10g %.10g %.10g'%distance(3,8,i,(3,2)))
    with open('spans.tsv','w') as f:
        print('W L y z C_hit08 C_hit16 C_delay P_hit08 P_hit16 P_delay G_ratio C_span P_span static_span'.replace(' ','\t'),file=f)
        for W in (2,3):
            for L in (32,48):
                G=table(W,L)[-1]
                for v in ((5,0),(3,4),(3,-4),(10,0),(6,8),(6,-8)):
                    a,b=[distance(W,L,i,v) for i in (0,1)]
                    ratio=G[v]/G[0,0]
                    t=np.array([a[2],b[2],-np.log(ratio)])
                    if v==(5,0):mark=t
                    d=5*t/mark
                    print(W,L,*v,*('%.12g'%u for u in (*a,*b,ratio,*d)),sep='\t',file=f)
                    print(W,L,v,*('%.7f'%u for u in d), '10%',*map(bool,abs(d/np.linalg.norm(v)-1)<.1))
