"""LAW-0198. Canonical graph vacuum and non-simultaneous readout."""
from flint import arb as A, arb_mat, arb_series, ctx
import numpy as np
import json
from scipy.sparse import csr_matrix
from fractions import Fraction as F
from math import factorial
from shared import get,covers
from common import intervals
ctx.prec=400
K=240
ctx.cap=K
B=10**12
Z=B*B
a=A.pi()/4
assert 3*(2+a.cosh())>A("9.9")
assert 3*(2+a.cosh())/A('3.5')-2>0
assert (3*(2+a.cosh())-2).acosh()/a<4
assert ((A(45).log()+A.pi())/a)**2<128
assert 3*(2+a.cosh())/A('.5')+2<22
order=10
print('d N i j gap absCommLo absCommHi, then (signedChargeErrorLo signedChargeErrorHi) BD U C. Units 1e-18')
def coeffs():
    x=arb_series([0,1])
    u=3*(2+a.cosh())/(2+x)-2
    v=(u+(u*u-1).sqrt()).log()/a
    m=v*v
    assert m[0].overlaps(((3*(2+a.cosh())/2-2).acosh()/a)**2)
    y=arb_series([1])
    rows=[]
    for r in range(order+1):
        rows.append([y[k] for k in range(K)])
        y=y*m
    return arb_mat(rows)
coeff=coeffs()
def probe(w,k,R):
    # G e0=-e0; Bᵀ v=e0 and f=G e0−v
    e=A(3)/100
    u=[e]+[A(0)]*(len(w)-1)
    v=[A(r.numerator)/r.denominator for r in w]
    t=[]
    for _ in range(k.max()+1):
        t.append(sum(x*y for x,y in zip(u,v)))
        u=[(1-e)*u[0]]+[(1-e)*a+e*b for a,b in zip(u[1:],u)]
    f=[A(1)]
    for j in range(1,len(k)):
        f.append(sum((t[k[i,j]]*f[i] for i in np.flatnonzero(R[:,j])),A(0)))
    f[0]=A(0)
    return f
def powers(P,D,x):
    # Split stochastic recurrence into two integer limbs.
    n=len(x)
    assert 0<D<n<=1024 and 1024*10*B<2**62
    v=[int((u*Z).mid().floor().unique_fmpz()) for u in x]
    assert all(abs(u*Z-t)<2 and abs(u)<8 for u,t in zip(x,v))
    h,l=np.array([divmod(j,B) for j in v],dtype=np.int64).T
    terms=[]
    for j in range(K):
        terms.append([A(u*B+z,j+2)/Z for u,z in zip(h.tolist(),l.tolist())])
        q,r=np.divmod(P@h,D)
        s=(r*B+P@l)//D
        h,l=q+s//B,s%B
    out=coeff*arb_mat(terms)
    for r in range(order+1):
        tail=A(24)*128**r*(A(2)/3)**K
        for j in range(n):out[r,j]+=A(0,tail)
    return out
def modes(Y,j,t):
    # C=cos(t w), S=sin(t w)/w, Q=w sin(t w)
    assert abs(t)<A(1)/15
    u=A(1)
    c,s,q=A(0),A(0),A(0)
    for k in range(order):
        c+=u*Y[k,j]
        s+=u*t/(2*k+1)*Y[k,j]
        q+=u*t/(2*k+1)*Y[k+1,j]
        u*=-t*t/((2*k+1)*(2*k+2))
    tail=2*256*(A(4)/15)**(2*order)/factorial(2*order)
    return tuple(y+A(0,tail) for y in (c,s,q))
def ticks(x):
    z=x*10**18
    return int(z.lower().floor().unique_fmpz()),int(z.upper().ceil().unique_fmpz())
def run(d,n,rows):
    X,R=get(d,n,0)
    z=np.rint(10**7*X).astype('int64')
    assert np.max(abs(z))<10**8
    dt=z[:,0]-z[:,0,None]
    assert np.array_equal(R,(dt>0)&(dt**2>sum((u-u[:,None])**2 for u in z.T[1:])))
    k=intervals(R)
    E=covers(R)
    assert np.array_equal(E,R & (k==0))
    H=(E|E.T).astype('int64')
    deg=H.sum(0)
    D=int(deg.max())
    P=csr_matrix(H+np.diag(D-deg))
    assert (P.sum(1)==D).all() and (P!=P.T).nnz==0 and P.min()>=0
    ages=R.sum(0)
    times=[A(j)/(16*n) for j in ages.tolist()]
    pairs=np.triu((~(R|R.T))&((csr_matrix(H)@H)>0),1)
    step=abs(ages-ages[:,None])*pairs
    i,j=np.unravel_index(np.argmax(step),step.shape)
    assert i<j and step[i,j]>0
    Y=powers(P,D,[A(int(l==i)) for l in range(n)])
    _,s,_=modes(Y,int(j),times[i]-times[j])
    result=[d,n,i,j,step[i,j],*ticks(abs(s))]
    for w in rows:
        x=probe(w,k,R)
        Y=powers(P,D,x)
        initial=sum(v*v for v in x)
        assert initial>0
        def charge(t):
            out=A(0)
            for l,y in enumerate(t):
                c,s,q=modes(Y,l,y)
                out+=c*c+s*q
            return out
        fixed=charge([A(1)/16]*n)
        assert fixed.overlaps(initial) and abs(fixed-initial)<A('1e-17')
        diff=charge(times)-initial
        result+=ticks(diff)
    print(*result,flush=True)
for d,u,c,data in json.load(open('witness.json')):
    rows=[list(map(F,w)) for w in [[2,-4,2] if d==2 else [1,-9,16,-8],u,c]]
    for n in (128,256,512,1024):run(d,n,rows)
assert [r.split()[0] for r in open('columns')]==['0']*24
