"""Finite free scalar order. Python 3 and python-flint 0.8.0."""
from flint import arb as R, acb, acb_mat as M, ctx
ctx.prec=256
def show(*xs):
    print(*(x.str(13) if isinstance(x,(R,acb)) else x for x in xs))
def weights(D,rho,m):
    return (R(1)/2 if D==2 else (rho/6).sqrt()/(2*R.pi()),-m*m/rho)
for r in (1,16,256,65536):
    rho=R(r)
    a,b=weights(2,rho,1)
    c,d=weights(4,rho,1)
    # 2D mean series at tau=2, using alternating remainder.
    t=y=a
    for k in range(1,41):
        t=t*(a*b*rho*2)/(k*k)
        y=y+t
    y=y+R(0,abs(t)/41**2)
    exact=R(2).bessel_j(0)/2
    assert y.overlaps(exact)
    # 4D area and exp(-u) test relative to 1/(2*pi).
    A=R.pi()*rho/24
    area=(R.pi()/A).sqrt()/2
    z=1/(2*A.sqrt())
    flat=2*R.pi()*area*c
    test=flat*(z*z).exp()*z.erfc()
    unit=2*R.pi()*area
    assert flat.contains(1) and not unit.contains(1)
    assert 0 < 1-test < 1/(A*R.pi()).sqrt()
    show('rho',r,'2D a b J0/2',a,b,y)
    show('4D a b area exp-test unit-hop-area',c,d,flat,test,unit)
def diag(items):
    h=M(len(items),len(items))
    for i,x in enumerate(items):
        h[i,i]=x
    return h
n=6
links=M(n,n)
for i,j in [(0,1),(0,2),(1,3),(2,3),(2,4),(3,5),(4,5)]:
    links[i,j]=1
counts=p=links
for i in range(2,n):
    p=p*links
    counts=counts+p
causal=M([[int(counts[i,j]!=0) for j in range(n)] for i in range(n)])
def kernel(D,rho,m,scale=1):
    a,b=weights(D,rho,m)
    a,b=a*scale,b/scale
    T=(causal if D==2 else links)*a
    p=K=T
    for j in range(2,n):
        p=(p*T)*b
        K=K+p
    return K
def near(A,B):
    E=A-B
    assert E.contains(M(n,n))
    assert all(abs(x)<R('1e-48') for x in E.entries())
def state(K,verbose=False):
    H=(K-K.transpose())*acb(0,1)
    e,L,U=H.eig(left=True,right=True,algorithm='rump')
    for z in e:
        assert z.imag.contains(0) and (z.real>0 or z.real<0)
    near(U*diag(e)*L,H)
    near(U*L,diag([1]*n))
    W=U*diag([z.real if z.real>0 else 0 for z in e])*L
    near(W.conjugate().transpose(),W)
    near(W-W.transpose(),H)
    near(W*W.transpose(),M(n,n))
    near(W*W,H*W)
    assert W[1,2].imag.contains(0) and abs(W[1,2].real)>0
    assert W[1,1].real>0 and W[2,2].real>0
    corr=W[1,2].real/(W[1,1].real*W[2,2].real).sqrt()
    if verbose:
        show('positive eigenvalues',*sorted(z.real for z in e if z.real>0))
        show('K05 W11 W22 ReW12 correlation trace',K[0,5].real,W[1,1].real,W[2,2].real,W[1,2].real,corr,W.trace().real)
    return W,corr
for D in (2,4):
    print('dimension',D)
    rho=R(16)
    K=kernel(D,rho,1)
    W,r=state(K,True)
    for label,s,Kr in [('source',2,kernel(D,rho,1,2)),('density',2**(D-2),kernel(D,rho*2**D,2))]:
        Wr,rr=state(Kr)
        near(Kr,K*s)
        near(Wr,W*s)
        g=1/R(s).sqrt()
        near(Wr*(g*g),W)
        near(Kr*(g*g),K)
        assert r.overlaps(rr)
        show(label,'ratio',Wr.trace().real/W.trace().real,'correlation',rr,'g',g)
# Exploratory after the normalization calculation. Recover a response ratio
# from symmetric noise separately, retaining a common unknown gain.
for D in (2,4):
    delta=int(D==2)
    rho=R(16)
    K=kernel(D,rho,1)
    W,_=state(K)
    a,b=weights(D,rho,1)
    target=K[0,5].real/K[0,1].real
    print('exploratory dimension',D)
    for tag,gain,added in [('SJ',1,0),('rescaled',3,0),('independent excess',1,R('0.01'))]:
        S=(W+W.transpose())*gain+diag([added*a]*n)
        B=(S*S).real
        A=(B[2,2]-4*B[1,2]+4*B[1,1])/(3+delta**2)
        u=(B[1,3]/A-2*delta)/3
        pred=delta+4*delta*u+3*u*u
        if not added:
            assert A.overlaps((gain*a)**2) and u.overlaps(a*b)
            assert pred.overlaps(target) and abs(pred-target)<R('1e-48')
        else:
            assert not pred.overlaps(target)
        show(tag,'u predicted observed relative-error',u,pred,target,abs(pred-target)/target)
