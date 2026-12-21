"""Analytical, interval and exploratory tests of the shifted endpoint prediction."""
import numpy as np
from flint import arb as A, ctx
ctx.prec=256
def say(label,*values):
    print(label,*[x.str(14) if isinstance(x,A) else x for x in values])
def det(t,l):
    return (t*l-8)**2-4*t*t
def band(d):
    return 2/(2**d+2.**-d)
def spec(d,s):
    nodes=5-4*np.cos(np.arange(d+1)*np.pi/d)
    return np.prod(nodes/(nodes+s)), s*4**(d+1)/(2**(d-1)*np.prod(nodes+s)*np.sqrt((1+s)*(9+s)))
def path(d):
    h=np.full(d,-2.)
    h[0]=h[-1]=-np.sqrt(8) if d>1 else -4.
    return np.eye(d+1)*5+np.diag(h,1)+np.diag(h,-1)
def measure(H,s,loss=None):
    E=np.linalg.inv(H)
    P=np.sqrt(E[0,0]*E[-1,-1])
    G=np.eye(len(H)) if loss is None else np.diag(loss)
    return E[0,-1]/P,np.linalg.inv(H+s*G)[0,-1]/P
P=A(65)/189
r=A(16)/65
V=(A('1.380649e-23')*300*P/A('1e-9')).sqrt()
say("P r rmsV",P,r,V)
for s in [1,4]:
    D=det(5+s,5+s)
    C=A(189)/D
    M=A(64*s)/D/A((1+s)*(9+s)).sqrt()
    y=C*r
    alt=A(16)/det(5+s,5+2*s)/P
    say("shift C M target doubleLoss gap 1pC_V double_V",s,C,M,y,alt,y-alt,y*P/1000,alt*P/1000)
    if s==1: assert y-alt>A('.01')
    assert abs(measure(path(3),s,[1,2,2,1])[1]-float(alt))<1e-14
for d in range(1,9):
    H=path(d)
    r,y=measure(H,1)
    assert abs(r-band(d))<1e-12
    for s in [1,4]:
        r,y=measure(H,s)
        assert abs(y-spec(d,s)[0]*r)<1e-12
    print('depth, delta, target at 4',d,format(r,'.11g'),format(y,'.11g'))
H=path(3)
Z=H.copy()
Z[1,2]=Z[2,1]=0
assert measure(Z,1)==(0.,0.)
assert np.allclose(measure(H,1),measure(7*H,7),rtol=1e-14,atol=1e-15)
g=np.diag([.43,1,1,2.75])
E=g@np.linalg.inv(H)@g
assert abs(E[0,-1]/np.sqrt(E[0,0]*E[-1,-1])-band(3))<1e-14
print("open, common scale and gains passed. depth 2 disguised as 3",measure(path(2),1))
assert measure(path(2),1)[0]>band(3)
# Two chains with distinct interiors. Keep extremal edges fixed by affine normalization.
def fill(H):
    lo,hi=np.linalg.eigvalsh(H)[[0,-1]]
    return np.eye(len(H))+(H-lo*np.eye(len(H)))*8/(hi-lo)
def test(H,s,d):
    r,y=measure(H,s)
    c,m=spec(d,s)
    eps=1-abs(r)/band(d)
    assert eps>=-1e-11
    err=abs(y-c*r)
    limit=m*np.sqrt(max(0,2*eps))
    assert err-limit<1e-9
    return eps,err,limit,err/limit if limit>1e-12 else 0.
for step in [.1,.01,.001,.0001]:
    out=test(fill(H+step*np.diag([0,1,1,0])),1,3)
    assert out[1]>0
    print('perturbation deficit error bound fraction',' '.join('%.9g'%x for x in (step,*out)))
rng=np.random.default_rng(37607)
for d in range(1,9):
    worst=0.
    for _ in range(1000):
        h=rng.uniform(.2,3,d)*rng.choice([-1,1],d)
        H=fill(np.diag(rng.normal(size=d+1))+np.diag(h,1)+np.diag(h,-1))
        for s in [1,4]:
            worst=max(worst,test(H,s,d)[-1])
    print("random worst fraction",d,format(worst,'.7g'))

