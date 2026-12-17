"""Static lapse response in the free face theory, two distinct flavors."""
import numpy as np
from math import pi
m=.1;h=.25;q=2/3
def vec(shape):return np.indices(shape).reshape(len(shape),-1).T
def B(a):return np.prod(1-q*np.sin(a/2)**2,axis=-1)
def z(a):return (m*m+6*h*(1-B(a)))/(h*B(a))
def energy(a,N=1.):return 2*np.arcsinh(.5*N*np.sqrt(z(a)))
def photon(p,N=1.):return 4*np.arcsinh(N*np.linalg.norm(np.sin(p/4)))
def shat(k):return 4*np.sum(np.sin(k/2)**2)
def vertex(a,b,xi):
    # Coefficients of 1 and 4 sin²(p0/2) in the static Fourier insertion.
    A=np.prod(1-q+q*np.cos((a-b)/2),axis=-1)
    C=np.prod(1-q+q*np.cos(a/2)*np.cos(b/2),axis=-1)
    return m*m+6*h*(A-C)+2*xi*shat((a-b)[0]),-h*C
def gt(a,t):
    E=energy(a)
    return np.exp(-E*t)/(2*h*B(a)*np.sinh(E))
def delta(a,b,t,xi):
    u,v=vertex(a,b,xi)
    x,y=z(a),z(b)
    def F(p):return (u-v*z(p))*gt(p,t)*h*B(p)
    same=abs(x-y)<1e-9
    out=(F(b)-F(a))/np.where(same,1,y-x)
    E=energy(a)
    dg=-(t+1/np.tanh(E))/(2*np.sinh(E))
    out[same]=(F(a)*dg-v*gt(a,t)*h*B(a))[same]
    return out/(h*h*B(a)*B(b))
def pair(a,p,t,xi):
    br=gt(p-a,t)
    return 2*np.dot(delta(a,a-2*p,t,xi),br)/np.dot(gt(a,t),br)
def scaled(a,p,t,xi):
    # Factor out the common lowest two-particle exponential before summing.
    b=a-2*p
    u,v=vertex(a,b,xi)
    x,y=z(a),z(b)
    same=abs(x-y)<1e-9
    E=energy(a)
    other=energy(p-a)
    low=np.min(E+other)
    def F(c):return gt(p-a,0)*gt(c,0)*np.exp(-t*(energy(c)+other-low))
    def term(c):return (u-v*z(c))*F(c)*h*B(c)
    out=(term(b)-term(a))/np.where(same,1,y-x)
    dg=-(t+1/np.tanh(E))/(2*np.sinh(E))
    out[same]=(term(a)*dg-v*F(a)*h*B(a))[same]
    return 2*np.sum(out/(h*h*B(a)*B(b)))/np.sum(F(a))
def slope(a,p,t,xi):return scaled(a,p,t,xi)-scaled(a,p,t+1,xi)
def mode(a,p,xi):
    b=a-2*p
    E=energy(a)
    W=E+energy(p-a)
    lo=W<W.min()+1e-9
    match=(energy(b)+energy(p-a)<W.min()+1e-9)&lo
    X=gt(a,0)*gt(p-a,0)
    u,v=vertex(a,b,xi)
    gain=2*np.sum((X*gt(b,0)*(u-v*z(a)))[match])/np.sum(X[lo])
    return lo.sum(),match.sum(),gain
def uniform(a,p):
    zero=np.zeros(3);pn=np.linalg.norm(p)
    def vals(N):
        E=energy(a,N)+energy(p-a,N)
        E0=2*energy(zero,N)
        G=photon(p,N)
        return np.array([G/pn,np.sqrt(E.min()**2-E0**2)/pn,E0,E.min()])
    x=vals(1.)
    d=(vals(1.00001)-vals(.99999))/(.00002*x)
    assert abs(d[0]-4*np.tanh(x[0]*pn/4)/(x[0]*pn))<1e-9
    assert abs(d[2]-4*np.tanh(x[2]/4)/x[2])<1e-9
    return x,d
def finite(a,p,t,xi,T):
    # Direct temporal Fourier sums, period T. Cosine halves the source matrix
    # except when +2P and -2P coincide on the coarse integer grid.
    k=2*pi*np.arange(T)/T
    x=4*np.sin(k/2)**2
    def g(a):return 1/(h*B(a)[:,None]*(x+z(a)[:,None]))
    def avg(w):return np.mean(w*np.cos(t*k),axis=1)
    W=g(p-a)
    dg=0
    for s in [-1,1]:
        if np.max(abs(np.sin((2+2*s)*p/2)))>1e-10:continue
        b=a+2*s*p
        u,v=vertex(a,b,xi)
        dg=dg-.5*g(a)*g(b)*(u[:,None]+v[:,None]*x)
    return 2*np.dot(avg(dg),avg(W))/np.dot(avg(g(a)),avg(W))
if __name__=='__main__':
    print('ray L photon-v pair-v ratio E0 Ep log-derivatives photon-v pair-v E0 Ep')
    for ray in [[1,0,0],[1,1,0]]:
        p=2*pi*np.array(ray)/8
        for L in [8,16,32]:
            a=2*pi*vec((L,)*3)/L
            x,d=uniform(a,p)
            print(''.join(map(str,ray)),L,*('%.8f'%u for u in [x[0],x[1],x[1]/x[0],*x[2:],*d]))
    print('ray L xi ground matching asymptote finite-lag slopes t=2,8,32,128,300,4096')
    for ray in [[1,0,0],[1,1,0]]:
        p=2*pi*np.array(ray)/8
        for L in [8,16,32]:
            a=2*pi*vec((L,)*3)/L
            for xi in (0,1/6):
                count,match,D=mode(a,p,xi)
                assert (match>0)==(L==8)
                F=[slope(a,p,t,xi) for t in [2,8,32,128,300,4096]]
                assert abs(F[-1]-D)<1e-7
                print(''.join(map(str,ray)),L,'%.5f'%xi,count,match,*('%.8f'%(v if abs(v)>1e-9 else 0) for v in [D,*F]))
                if L==8:
                    for t in (2,8):
                        assert abs(scaled(a,p,t,xi)-pair(a,p,t,xi))<1e-9
                        assert abs(2*finite(a,p,t,xi,256)-pair(a,p,t,xi))<1e-9
