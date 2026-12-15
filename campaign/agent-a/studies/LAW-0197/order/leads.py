"""Certify a global attenuation and instantiate all 400 real Ward components per site."""
import numpy as np
from fractions import Fraction
from math import comb

def charge(R,k,w,B,G,P,p,v):
    n=len(R)
    e=Fraction(3,100)
    def entry(j):
        return e*sum(a*comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(w) if i<=j)
    h=[entry(j) for j in range(k.max()+1)]
    def mod(q):
        return q.numerator*pow(q.denominator,-1,p)%p
    assert np.array_equal(B[R],np.array([mod(x) for x in h])[k[R]])
    b=np.array([mod(abs(x)) for x in h],float)[k]*R
    # Independent upper bounds using fixed-point outward rounding.
    D=10**6
    u=np.array([-((-abs(x)*D)//1) for x in h],dtype='int64')[k]*R
    assert u.max()<D and n*D*(4000*D)<2**63
    def recur(b,u,sites):
        r=np.zeros(n)
        bound=np.zeros(n,dtype='int64')
        for i in sites:
            r[i]=(1+b[:,i]@r)%p
            bound[i]=D+(u[:,i]@bound+D-1)//D
            assert bound[i]<4000*D and r[i]
        return r,int((bound.max()+D-1)//D)
    r,M=recur(b,u,range(n))
    c,N=recur(b.T,u.T,reversed(range(n)))
    assert int(u.max())**2*int(R.sum())<2**63
    norm2=n+int((u*u).sum()//(D*D))+1
    # Coordinates in weighted wire spaces. Matrix products are reduced before reuse.
    assert 2*n*p*p<2**53
    invr=np.array([pow(int(a),-1,p) for a in r],float)
    s=(-G.T@P)%p
    a=s*invr[:,None]%p
    assert np.array_equal((P+((B+np.eye(n))%p).T@((r[:,None]*a)%p))%p,s)
    # Gram tensors encode the compressed currents. All entries of all
    # 20x20 matrices checked, including cross-mode coherences.
    def gram(x):
        return ((x[:,:,None]*x[:,None,:])%p).reshape(n,400)
    def scale(x,f):
        return x*f[:,None]%p
    incoming=(gram(P)+b.T@scale(gram(a),r))%p
    outgoing=scale(gram(a),(1+b@c)%p)
    # Explicit residual square, via expanding each incoming (u-a)(u-a)^T.
    cross=(s[:,:,None]*a[:,None,:]%p).reshape(n,400)
    reject=scale((incoming-cross-cross.reshape(n,20,20).transpose(0,2,1).reshape(n,400)
                  +scale(gram(a),r))%p,c)
    divergence=(scale(incoming,c)-scale(outgoing,r)-reject)%p
    assert not np.any(divergence) and np.any(reject[v])
    # Complete-cut balance after routing boundary ports. Modal support
    # excludes isolated bypasses. Accepted outputs contribute gram(s)/M.
    assert not np.any(P[~(R.any(0)|R.any(1))])
    initial=N*gram(P).sum(0)%p
    final=(scale(gram(P),N-c)+reject+scale(gram(a),r)).sum(0)%p
    assert np.array_equal(initial,final)
    # The two-route dark output sees transported charge on this band.
    E=R&(k==0)
    routes=(k==2)&((1.*E@E)==2)&s.any(1)[:,None]
    x,y=map(int,np.argwhere(routes)[0])
    assert h[2]!=0 and h[2]/2+h[0]**2!=0
    return M,N,M*N*norm2,x,y
