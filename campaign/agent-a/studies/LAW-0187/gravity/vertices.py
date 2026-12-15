"""LAW-0187 half-link current, all aliases and tree exchange, time last."""
from itertools import product,permutations
from math import factorial,pi
import numpy as np
h=.25
m=.1
beta=2
bands=np.array(list(product((0,1),repeat=4)))
def K(p):return m*m+6*h*(1-np.prod((2+np.cos(p))/3))
def fine(P):return 2*np.sin(P/4) # derivative in units of a fine link angle
def coarse(p):return 2*np.sin(p/2)
def leg(k):
    return np.r_[k,1j*np.arccosh((3+m*m/(2*h))/np.prod((2+np.cos(k))/3)-2)]
def table():
    for s in bands[1:]:
        axes=np.flatnonzero(s)
        n=len(axes)
        # One row per center -> corner route. Inactive axes have no step.
        for signs in product((1,-1),repeat=n):
            v=np.zeros(4)
            v[axes]=signs
            for perm in permutations(axes):
                y=np.zeros(4)
                mid=np.zeros((4,4))
                for i in perm:
                    y[i]=v[i]/4
                    mid[i]=y
                    y[i]*=2
                yield s,v,mid,1/(81*factorial(n))
S,V,X,W=map(np.asarray,zip(*table()))
assert len(S)==632 and abs(W.sum()-80/81)<1e-13
def form(p):return np.prod(np.cos(p/2)**S,axis=1)
def current(a,b):
    """Full angle vertex indexed by (band, link). Analytic bilinear, no conjugation."""
    k=b-a
    P=k+2*pi*bands
    phase=1-2*((bands@S.T)%2)
    diff=form(b)*np.exp(.5j*(V@a))-form(a)*np.exp(-.5j*(V@b))
    plane=np.exp(1j*((P@X.reshape(-1,4).T).reshape(16,-1,4)))
    J=-6j*h*np.sum((phase*W*diff)[:,:,None]*V*plane,axis=1)
    assert np.max(abs(np.sum(fine(P)*J,axis=1)-(K(b)-K(a))))<1e-9
    return J
def fd(a,b,n,u):
    # Evaluate local A_b^* A_a at each center in coarse cell zero. Subtract
    # the zero-field value by central differences. Recombine cosine and sine.
    P=b-a+2*pi*n
    phase=(X+S[:,None,:]/2)@P
    at=(S+V)/2
    result=0j
    for wave,scale in [(np.cos,1),(np.sin,1j)]:
        t=(V*wave(phase))@u
        def H(e):
            val=0
            for s in bands[1:]:
                i=(S==s).all(axis=1)
                def M(p):return np.exp(1j*(at[i]@p+e*t[i])).mean()
                val-=6*h*(2.**s.sum()/81)*M(b).conj()*M(a)
            return val
        eps=2e-5
        result+=scale*(8*(H(eps)-H(-eps))-(H(2*eps)-H(-2*eps)))/(12*eps)
    return result
def pull(a,b):
    k=b-a
    P=k+2*pi*bands
    # Multilinear interpolation of sites, longitudinal pullback of coarse links.
    C=np.cos(P/4)
    site=np.prod(C*C,axis=1)
    A=np.column_stack([(-1.)**bands[:,i]*C[:,i]/2*np.prod(np.delete(C,i,1)**2,axis=1)
                       for i in range(4)])
    Q=coarse(k)
    assert np.max(abs(A*Q-site[:,None]*fine(P)))<1e-9
    j=np.sum(A*current(a,b),axis=0)
    T=np.outer(j,j)/(2*h)-np.eye(4)*(K(a)+K(b))/2
    assert abs(j@Q-K(b)+K(a))<1e-9
    assert np.linalg.norm(T@Q-j*(K(b)-K(a))/(2*h)+Q*(K(a)+K(b))/2)<1e-9
    return j,T
def soft(p):
    j,T=pull(p,p)
    d=2*h*np.sin(p)*np.prod((2+np.cos(p))/3)/((2+np.cos(p))/3)
    assert np.linalg.norm(j-d)<1e-9
    assert np.linalg.norm(T[3]/d[3]-d/(2*h))<1e-9
    return d/(2*h)
def exchange(a,b,c,d):
    # J(b,d) uses +2πn instead of −2πn. A 4π translation of a
    # wavevector flips its midpoint component when n_i=1.
    J=current(a,c)
    L=current(b,d)*((-1.)**bands)
    Q=fine(c-a+2*pi*bands)
    y=np.sum(Q*Q,axis=1)
    proj=np.sum(J*Q,axis=1)*np.sum(L*Q,axis=1)/y
    w=np.sum(J*L,axis=1)
    A=w/(16*beta*y)
    assert np.max(abs(proj))<1e-9 and np.max(abs(A.imag))<1e-9
    assert abs(np.sum(A)-np.sum((w+2*proj)/(16*beta*y)))<1e-9
    return A.real
if __name__=='__main__':
    rng=np.random.default_rng(187)
    err=[]
    for n in bands:
        a,b,u=rng.normal(size=(3,4))
        j,T=pull(a,b)
        assert np.linalg.norm(T-pull(b,a)[1].conj())<1e-9
        J=current(a,b)
        err.append(abs(fd(a,b,n,u)-J[n@[8,4,2,1]]@u))
    assert max(err)<1e-9
    print('632 routes, 16 phase derivatives, coarse and fine Ward passed tolerance 1e-9')
    print('r energy direct-light direct-other crossed-light crossed-other total dPy dPz ratio')
    prev=None
    for denom in [4,8,16,32,64,128]:
        r=pi/denom
        p=np.array([leg(k*r) for k in np.array([[2,0,1],[0,2,1],[2,1,0],[0,1,2]])])
        a,b,c,d=p
        assert max(abs(K(t)) for t in p)<1e-12 and np.max(abs(a+b-c-d))<1e-12
        f=exchange(a,b,c,d)
        g=exchange(a,b,d,c)
        defect=np.array([1,1,-1,-1])@np.array([soft(t) for t in p])
        total=f.sum()+g.sum()
        assert abs(total)>1e-9 and abs(defect[1])>1e-10
        assert abs(defect[3])+abs(defect[0])+abs(defect[1]+defect[2])<1e-9
        print(*('%.9g'%v for v in [r,a[3].imag,f[0],f[1:].sum(),g[0],g[1:].sum(),total,
                       defect[1].real,defect[2].real]),'%.5f'%(prev/defect[1].real if prev else 0))
        prev=defect[1].real
    print('crossed check: r distinct neutral t, same-flavor s, sum')
    for denom in [4,8,16,32]:
        r=pi/denom
        a,b,c,d=[leg(k*r) for k in np.array([[2,0,1],[0,2,1],[2,1,0],[0,1,2]])]
        t=exchange(a,-d,c,-b)
        s=exchange(a,-d,-b,c)
        assert np.max(abs(t+exchange(a,b,c,d)))<1e-10
        assert abs(t.sum())>1e-9 and abs((s+t).sum())>1e-9
        print(*('%.9g'%v for v in [r,t.sum(),s.sum(),(t+s).sum()]))
