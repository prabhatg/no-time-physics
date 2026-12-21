"""Synthetic comparison with the changing post pitch and reciprocal filters."""
from flint import arb as R, acb as C, acb_mat as Mat, ctx
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from hashlib import sha256
ctx.prec=320
print('plan',sha256(Path(__file__).with_name('filtersplan.md').read_bytes()).hexdigest())
def show(*args):
    print(*(a.str(12) if isinstance(a,R) else a for a in args))
def ph(x):return C(0,x).exp()
def field(w,y):
    if w<0:return field(-w,y).conjugate()
    z=(w/R('.88'))**2-R('.75')**2
    return (ph(y*z.sqrt()) if z>0 else C((-y*(-z).sqrt()).exp()))/y
freq=[R('.36'),R('1.4'),R('5.1'),2*R.pi()]
step=R('.37')
challenge=2*R.pi()/step
near=R('.85')
x=R('.6')
d=R('.8')*(x.cos()-R('.1')*x*x.sin())
far=near+d
def contrast(f):
    def amp(w):return abs(f[0](w)/f[1](w))**2
    return (amp(R(0))/amp(challenge)).log()/2
def fit(y,onset,delta,bands):
    w=[R(0)]+bands+[-z for z in bands]
    A=Mat([[ph(z*(onset+i*delta)) for i in range(len(w))] for z in w])
    f=Mat([[field(z,y)] for z in w])
    b=A.solve(f)
    assert all(abs(z.imag)<R('1e-40') for z in b.entries())
    taps=[z.real for z in b.entries()]
    def eval_at(z):
        return sum(t*ph(z*(onset+i*delta)) for i,t in enumerate(taps))
    for z in w:
        assert abs(eval_at(z)-field(z,y))<R('1e-30')
    show('taps and L1',len(taps),sum(abs(z) for z in taps))
    return eval_at
def Q(A,B):
    u,v,x=(j-i for i,j in zip(A,B))
    return 2*u*v-x*x
# Exact rational coasting toy with 3 fronts, two rails and 5 integer pitch tags.
E=[(F(t), F(t,2)+i*F(t+2,11)+F(n,13),F(i*(7-t),10))
   for t in range(3) for i in range(2) for n in [-2,-1,0,1,2]]
for pct in [95,105]:
    q=F(pct,100)
    for a,b in combinations(E,2):
        u,v,x=(j-i for i,j in zip(a,b))
        assert 2*u*q*v-q*x**2==q*Q(a,b)
    s=(R(pct)/100).sqrt()
    show('pitch percent, true relative T and D, unordered pairs',pct,s,len(list(combinations(E,2))))
    assert s*R('1.01')<R('.99') if pct==95 else s*R('.99')>R('1.01')
    # Same filter for both directions. Dilation can change the physical path onset.
    f=[fit(y,s*y,step,freq) for y in (near,far)]
    z=contrast(f)
    show('new frequency, old grid contrast',challenge,z)
    assert abs(z)<R('1e-30')
    g=[fit(y,s*y,R('.31'),freq+[challenge]) for y in (near,far)]
    assert abs(contrast(g)-R('.75')*d)<R('1e-30')
    show('new grid contrast',contrast(g))
truth=contrast([lambda w:field(w,near),lambda w:field(w,far)])
assert truth>R('.42') and (truth-R('.75')*d).contains(0)
show('true contrast',truth)
# A calibrated transfer, dimensionless y times the response. One sample at cutoff.
for y in (near,far):
    data=[C(1) if j==10 else field(R(66*j)/1000,y)*y for j in range(1,20)]
    H=Mat([[data[i+j] for j in range(10)] for i in range(10)])
    assert abs(H.det())>0
    inv=H.inv()
    norm=max(sum(abs(inv[i,j]) for j in range(10)) for i in range(10))
    show('path abs(det) inverse-row-norm entry tolerance',y,abs(H.det()),norm,1/(10*norm))
print('passed')
