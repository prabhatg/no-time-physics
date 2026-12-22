"""Separate post-primary qutrit test. Conditional on nine measured inputs."""
from transfer import mu,sd,lift,np
from itertools import permutations
from scipy.optimize import brentq
from scipy.special import logsumexp
orders=list(permutations(range(3)))
def phases(data):
    x=data[...,6];y=data[...,7];z=data[...,8];delta=data[...,9]
    a,b,c=np.sin(x),np.sin(y),np.sin(z)
    A,B,C=np.cos(x),np.cos(y),np.cos(z)
    w=np.exp(1j*delta)
    V=np.stack([A*C,a*C,c/w,-a*B-A*b*c*w,A*B-a*b*c*w,b*C,
                a*b-A*B*c*w,-A*b-a*B*c*w,B*C],axis=-1).reshape(x.shape+(3,3))
    V*= (lift(data)/np.diagonal(V,axis1=-2,axis2=-1))[...,None,:]
    T=data[...,[0,3,5],None]*V.conj().swapaxes(-1,-2)
    l,v=np.linalg.eig(T)
    assert np.max(abs(l.imag))<1e-12 and np.min(l.real)>0
    v=np.take_along_axis(v,np.argsort(l.real)[...,None,:],axis=-1)
    out=[]
    for order in orders:
        Q,_=np.linalg.qr(v[...,list(order)])
        K=Q.conj().swapaxes(-1,-2)@T@Q
        assert np.max(abs(np.tril(K,-1)))<1e-12
        r=K[...,0,1]*K[...,1,2]*K[...,0,2].conj()
        assert np.min(abs(r))>1e-22
        out.append(r/np.abs(r))
    return np.stack(out,axis=-1)
def angle(A):return np.angle(np.exp(1j*A))
def evaluate(data,N,details=False):
    grid=np.linspace(-np.pi,np.pi,N+1)
    D=np.tile(data,(N+1,1))
    D[:,9]=grid
    p=phases(D)
    assert np.max(abs(angle(np.diff(np.unwrap(np.angle(p),axis=0),axis=0))))<.12
    def at(delta,j):
        a=data.copy();a[9]=delta
        return phases(a)[j]
    roots=[]
    for j in range(6):
        for hand in [1,-1]:
            z=np.exp(-hand*2j*np.pi/3)
            w=z*p[:,j]
            candidates=np.flatnonzero(w.imag[:-1]*w.imag[1:]<=0)
            sol=[]
            for k in candidates:
                t=brentq(lambda t:(at(t,j)*z).imag,grid[k],grid[k+1],xtol=5e-14)
                if (at(t,j)*z).real>0:
                    assert abs(at(t,j)*z-1)<1e-9
                    sol.append(t)
            if details: print(orders[j],hand,'roots',*('%.9f'%a for a in sol))
            roots.append(sol)
    logs=[]
    for sol in roots:
        for x in sol:
            pulls=[(x-mu[9]+2*np.pi*j)/sd[9] for j in range(-2,3)]
            logs.append(logsumexp(-.5*np.square(pulls))+.5*np.log(2*np.pi)-np.log(sd[9]*12*len(sol)))
    dist=min(abs(angle(t-mu[9])) for sol in roots for t in sol)/sd[9]
    return len(logs),dist,logsumexp(logs)/np.log(10.)
if __name__=='__main__':
    X=np.roll(np.eye(3),1,axis=0)
    omega=np.exp(2j*np.pi/3); Z=np.diag([1,omega,omega**2])
    assert np.max(abs(Z@X-omega*X@Z))<1e-14
    print('phases at measured centre',*('%.7f'%a for a in np.angle(phases(mu))))
    r=evaluate(mu,4096,True)
    assert np.allclose(r,evaluate(mu,8192),rtol=1e-8)
    print('count, min pull and log10 constrained/free BF: %d %.6g %.6g'%r)
    for n in [1,5]:
        a=[]
        for i in [0,3,5,6,7,8]:
            for sign in [-1,1]:
                x=mu.copy();x[i]+=sign*n*sd[i]
                a.append(evaluate(x,2048))
        print('one-axis stress',n,'min pull %.6g max log10 BF %.6g'%(min(t[1] for t in a),max(t[2] for t in a)))
