"""Residual verifier. Eigenvectors and solves propose dyadics only."""
import numpy as np
from flint import arb,ctx
from fractions import Fraction as Rat
from math import comb
from scipy.linalg import solve_triangular
from model import cases
from shared import get
from common import intervals
ctx.prec=112
base=2**18
D=base**3
def propose(x):
    assert np.max(abs(x))<4
    return np.rint(D*x).astype('int64')

def product(a,b):
    """Exact floor(a b / 2^54). All absolute grouped dot sums <3*1024*2^40."""
    def split(x):
        assert x.min()>-4*D and x.max()<4*D
        return [(x%base)*1., ((x//base)%base)*1., (x//(base**2))*1.]
    x,y=split(a),split(b)
    carry=0
    for i in range(5):
        z=sum(x[j]@y[i-j] for j in range(3) if 0<=i-j<3).astype('int64')+carry
        carry=z//base
        if i==3: low=z%base
    assert abs(z).max()<2**44
    return z*base+low

def test(d,n,name,row,m):
    _,R=get(d,n,0)
    k=intervals(R)
    e=Rat(3,100)
    def layer(j):
        return e*sum(a*comb(j,i)*e**i*(1-e)**(j-i) for i,a in enumerate(row) if i<=j)
    tab=[layer(j) for j in range(k.max()+1)]
    B=np.array([int(x*D) for x in tab],dtype='int64')[k]*R-D*np.eye(n,dtype='int64')
    g=solve_triangular(B/D,np.eye(n))
    G=propose(g)
    A=(G-G.T)//2
    l,u=np.linalg.eigh(1j*(g-g.T)/2)
    Q=propose(((u*np.sqrt(abs(l)))@u.conj().T).real)
    P=product(Q,Q.T)
    # r bounds max entry of B_exact G_dyadic - I (column sums of G).
    def one(x,axis):
        assert abs(x).max()<4*D
        return int((abs(x)//1024+1).sum(axis).max())*1024
    r=(arb(int(abs(product(B,G)-D*np.eye(n,dtype='int64')).max())+1)+arb(one(G,0))/D)/D
    assert n*r < arb(1)/2
    dg=(arb(one(G,1))/D)*r/(1-n*r)
    da=dg+arb(1)/D
    # Norm bound on P^2+A_exact^2. A and P dyadic, X=QQ^T positive.
    s=product(P,P)+product(A,A)
    err=arb(n)*(int(abs(s).max())+2)/D
    pa=arb(n)/D
    aa=n*da
    # P is symmetric. Rounding makes A skew to within one integer unit.
    # one(A,1) rounds each absolute entry upward by at least that unit,
    # so bounds both row and column sums and hence the spectral norm.
    assert np.array_equal(P,P.T) and abs(A+A.T).max()<=1
    err+=pa*(2*arb(one(P,1))/D+pa)+aa*(2*arb(one(A,1))/D+aa)
    delta=(err.sqrt()+pa).upper()
    assert delta<arb('0.0001')
    # A maximal site m gives F[:,m]=H C[:,m].

    assert not R[m].any()
    def entry(x,rad):
        return arb(int(x))/D+arb(0,rad)
    cr=[];ci=[]
    for i in range(n):
        a,b=entry(P[i,m],delta),entry(A[i,m],da)
        cr.append(a*a-b*b)
        ci.append(2*a*b)
    qr=cr.copy(); qi=ci.copy()
    zr=[arb(0)]*n; zi=zr.copy()
    for i in reversed(range(n)):
        for j in np.flatnonzero(R[i]):
            t=4*entry(P[i,j],delta)*entry(A[i,j],da)
            v=entry(G[i,j],dg)
            qr[i]+=t*zr[j]
            qi[i]+=t*zi[j]
            zr[i]+=v*qr[j]
            zi[i]+=v*qi[j]
    def defect(x,y):
        return sum(a*a-b*b for a,b in zip(x,y))
    bare,dress=defect(cr,ci),defect(qr,qi)
    # Replay the conservative common lower bounds, independent of rounding
    # variations in the dyadic proposals. Preserve weaker commutation results.
    assert bare>arb('4e-8') and dress>arb('4e-8')
    overlap=lambda x,y:sum(a*b for a,b in zip(x,y))
    cb,cd=overlap(cr,ci),overlap(qr,qi)
    strong=(d==2 and (n!=256 or name=='U'))
    if strong:
        assert abs(cb)>arb('1e-8') and abs(cd)>arb('1e-8')
    print(d,n,name,m,'bare,dressed defect >4e-8','noncommuting' if strong else 'no joint claim',flush=True)
if __name__=='__main__':
    for args,s in zip(cases(),open('sites.tsv'),strict=True):
        d,n,name,m=s.split()
        assert args[:3]==(int(d),int(n),name)
        test(*args,int(m))
