"""Paired quantum gates. Full Gibbs sums and independent small matrix checks."""
from math import comb, exp, log
import numpy as np
from flint import arb as A, ctx

def direct(k,l):
    d,h=2*(k+1),2*(l+1)
    D=d*h
    gap=42.5+log(D-1)
    G=np.full((D,D),1./D)
    I=np.eye(D)
    R=I-G
    H=gap*R
    rho=(G+exp(-gap)*R)/(1+(D-1)*exp(-gap))
    alpha=(1-exp(-gap))/(1+(D-1)*exp(-gap))
    tags=[np.arange(D)//h<8,np.arange(D)%h<8]
    f=np.array([t.mean() for t in tags])
    Q=[np.diag(t.astype(float))-m*I for t,m in zip(tags,f)]
    variance=f*(1-f)
    err=[abs(np.trace(rho)-1)]
    tr=lambda X,Y: np.einsum('ij,ji->',X,Y)
    def change(tags):
        mask=np.ones((D,D),dtype=bool)
        for t in tags:mask&=t[:,None]==t[None,:]
        return tr(H,rho*mask-rho)
    for i in range(2):
        for j in range(2):
            pt=tags[0]==bool(i)
            qt=tags[1]==bool(j)
            err.append(abs(np.diag(rho)[pt&qt].sum()-pt.mean()*qt.mean()))
            a,b=Q[i],Q[j]
            deph=2*tr(a@H@b,rho)-tr(H@a@b+a@b@H,rho)
            chi=tr(G@a@G,b)/(1+(D-1)*exp(-gap)) + tr(R@a@R,b)*exp(-gap)/(1+(D-1)*exp(-gap))
            chi+=alpha/gap*tr(G@a@R+R@a@G,b)
            vv=(i==j)*variance[i]
            est=(2*alpha/gap+(D-2)*exp(-gap)/(1+(D-1)*exp(-gap)))*vv
            err.extend([abs(chi-est),abs(deph-2*alpha*gap*vv)])
    separate=sum(change([t]) for t in tags)
    together=change(tags)
    err.extend([abs(separate-2*alpha*gap*variance.sum()),abs(together-alpha*gap*(1-np.prod(1-2*variance)))])
    assert max(err)<1e-10
    print(k,l,'separate %.9f joint %.9f all residuals < 1e-10'%(separate,together))

print('direct pair matrix audit')
for k,l in [(0,0),(0,4),(4,5),(7,7)]:direct(k,l)
ctx.prec=192
L,N=64,512
Z=1+A('-42.5').exp()
p=[A(min(4,k+1))/(k+1) for k in range(N+1)]
v=[x*(1-x) for x in p]
prob=[A(comb(N,k)*63**(N-k))/64**N for k in range(N+1)]
V=sum(q*s for q,s in zip(prob,v))
mean=sum(q*s for q,s in zip(prob,p))
pp=sum(q*s*s for q,s in zip(prob,p))
joint=sep=chi=norm=pair=A(0)
# Exact multinomial probabilities rounded outwards. Use symmetry under swapping the sites.
for k in range(N//2+1):
    w=comb(N,k)
    for j in range(k,N-k+1):
        r=A(w*comb(N-k,j)*62**(N-k-j)*(2 if j>k else 1))/64**N
        D=4*(k+1)*(j+1)
        gap=A('42.5')+A(D-1).log()
        re=(Z-1)/((D-1)*Z)
        alpha=1/Z-re
        norm+=r
        pair+=r*p[k]*p[j]
        s=(v[k]+v[j])/2
        chi+=r*s*(2*alpha/gap+re*(D-2))
        sep+=r*alpha*gap*2*s
        joint+=r*alpha*gap*(2*s-2*v[k]*v[j])
assert norm.contains(1)
cost=pp-pair
cost0=pp+(L-1)*pair-L*mean**2
d=A('.04')-cost
d0=A('.04')-cost0
def bound(a):
    lo,hi=A(1),A(64)
    def f(y):return y.tanh()/y
    assert f(lo)>a>f(hi)
    for _ in range(112):
        y=(lo+hi)/2
        if f(y)>a:lo=y
        else:
            assert f(y)<a
            hi=y
    return 4*V*lo*lo.tanh(),4*V*hi*hi.tanh()
bmin,bmax=bound(d/V)
umin,umax=bound(d0/V)
out=lambda s,t: print(s,t.str(14))
print('canonical 512,64 all site occupations, per cell')
for s,t in [('gate variance given counts',V),('mobile cost',cost),('uniform cost',cost0),
            ('extra Kubo cost',chi),('mobile modulus',d-chi),('uniform modulus',d0-chi),
            ('one projected mode threshold',bmin.union(bmax)),('63/64 floor',bmin*63/64),
            ('full 64-mode floor',(bmin*63+umin)/64),
            ('fresh single',sep),('single specimen joint',joint),('ratio',joint/sep)]:
    out(s,t)
assert d>chi and d0>chi
assert joint<A('.99')*bmin*63/64 < bmax < sep

# Exploratory strengthening. Constant pair Hilbert space and K-independent spectrum.
gap=A(48)
q=(-gap).exp()
alpha=(1-q)/(1+3*q)
W=(2*(1-alpha)).sqrt()
def moments(x):
    if x==1:return A(0),A(0)
    b=(x-A('0.5'))/alpha
    assert abs(b)*(1+W)<A('0.5')
    return A('0.25')-b*b*(1+W*W),-2*b*b*W
m=[moments(x) for x in p]
avg=sum(r*s[0] for r,s in zip(prob,m))
joined=A(0)
for k in range(N//2+1):
    w=comb(N,k)
    for j in range(k,N-k+1):
        r=A(w*comb(N-k,j)*62**(N-k-j)*(2 if j>k else 1))/64**N
        joined+=r*(m[k][0]*m[j][0]-m[k][1]*m[j][1]/2)
extra=V-((1+q)/(1+3*q)-2*alpha/gap)*avg
fresh=2*gap*alpha*avg
both=2*gap*alpha*(avg-joined)
print('exploratory fixed spectral pair')
for s,t in [('orientation tweak',W),('extra Kubo cost',extra),('mobile modulus',d-extra),
            ('fresh single',fresh),('single specimen joint',both)]:
    out(s,t)
assert d>extra and both<A('.99')*bmin*63/64 < bmax < fresh

# Passivity identity checked directly on a pair and violated by a 3-site term.
print('exploratory products of X')
for n in (2,3):
    X=np.array([[0.,1.],[1.,0.]])
    R=X
    for _ in range(n-1):R=np.kron(R,X)
    H=-R
    rho=(np.eye(len(H))+np.tanh(1.)*R)/len(H)
    def dephase(t):
        return np.where(t[:,None]==t[None,:],rho,0)
    def change(r):
        return np.trace((r-rho)@H)
    t=np.arange(len(H))
    S=sum(change(dephase(t>>i&1)) for i in range(n))
    J=change(dephase(t))
    parity=np.array([(-1)**int(i).bit_count() for i in t])
    R0=change(parity[:,None]*rho*parity[None,:])
    print(n,'separate %.9f joint %.9f parity %.9f'%(S,J,R0))
    assert abs(S-n*J)<1e-12 and (n==3 or abs(J-S/2-R0/4)<1e-12)
