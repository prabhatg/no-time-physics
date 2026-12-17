"""Synthetic equal-emission Gaussian likelihood. H0=c=a_today=1."""
import numpy as np
from scipy.special import beta, hyp2f1, roots_legendre
from scipy.spatial.distance import cdist
import z3 as z
p=5
om=.315
def eta(u):
    return 2*u/np.sqrt(om)*hyp2f1(1/6,.5,7/6,-(1-om)/om*u**6)
def radial(m):
    return 2*np.pi*beta(1.5,m+1)
def overlap(d):
    # Integrate product of two unit radial windows at separation d.
    # Break at each change of the positive-part polynomial.
    x,w=roots_legendre(14)
    out=np.zeros_like(d)
    keep=(d>0)&(d<2)
    D=d[keep,None]
    total=0.
    edges=[np.maximum(D-1,0),abs(1-D),np.ones_like(D)]
    for l,h in zip(edges,edges[1:]):
        r=(l+h)/2+x*(h-l)/2
        def F(y):return np.maximum(0,1-y*y)**(p+1)
        term=r*(1-r*r)**p*(F(r-D)-F(r+D))
        total+=np.sum(w*term*(h-l)/2,axis=1)
    out[keep]=np.pi*total/((p+1)*d[keep])
    out[d==0]=radial(2*p)
    return out
u=(1/3.33)**.5
L=eta(1.)-eta(u)
# Twelve pointing groups with four sky samples per group.
def mask():
    for mu in [-.62,.62]:
        for j in range(6):
            for h in [-.04,.04]:
                for r in [-.05,.05]:
                    c=mu+h
                    a=j*np.pi/3+r
                    yield (np.sqrt(1-c*c)*np.cos(a),np.sqrt(1-c*c)*np.sin(a),c)
rays=np.array(list(mask()))
d=cdist(rays,rays)*L
n=len(rays)
def cov(N):
    t,w=roots_legendre(N)
    v=u*(t+1)/2
    dv=w*u/2
    measure=dv*2*v**8/np.sqrt(om+(1-om)*v**6)
    R=eta(u)-eta(v)
    den=radial(p)*sum(measure*R**(3+2*p))
    weight=measure*R**(3+4*p)/den**2
    D,indices=np.unique(d.ravel(),return_inverse=True)
    J=overlap(D[:,None]/R)
    S=(J@weight)[indices].reshape(n,n)
    assert abs(S[0,0]/(radial(2*p)*sum(weight))-1)<1e-12
    assert np.linalg.eigvalsh(S)[0]>0
    return S
K=cov(96); K2=cov(192)
err=np.max(abs(K-K2))/K[0,0]
assert err<1.e-8
B=np.column_stack([np.ones(n),rays])
Q=np.linalg.qr(B,mode='complete')[0][:,4:]
assert abs(Q.T@B).max()<1.e-12
print('rays projected z chi eta',n,n-4,2.33,'%.9f %.9f'%(L,eta(u)))
print('point_rms_per_A amplitude nearest_corr','%.9f %.9g %.9f'%(np.sqrt(K[0,0]),.003/np.sqrt(K[0,0]),K[0,1]/K[0,0]))
print('relative quadrature change <1e-8')
S=Q.T@(K/K[0,0])@Q
I=np.eye(n-4)
N=Q.T@(np.diag((1+.1*rays[:,2])**2)+.1*np.exp(-.5*(d/L/.2)**2))@Q
C=N+S
assert np.max(abs(Q.T@np.ones_like(K)@Q))<1e-12
obs=np.linalg.cholesky(C)@np.random.default_rng(263).standard_normal(n-4)
def logdet(x):return np.linalg.slogdet(x)[1]
def likelihood(x):return -.5*(logdet(x)+obs@np.linalg.solve(x,obs))
print('model expected_ln_ratio realized_ln_ratio')
for name,x in [('homogeneous',N),('independent',N+I*np.trace(S)/(n-4)),('metric_copy',C)]:
    kl=.5*(np.trace(np.linalg.solve(x,C))-(n-4)+logdet(x)-logdet(C))
    print(name,'%.8f %.8f'%(abs(kl),likelihood(C)-likelihood(x)))
    assert kl>=-1.e-10
print('amplitude_relative loglike_minus_null')
for a in (0,.25,.5,1,1.5,2):
    print(a,'%.8f'%(likelihood(N+S*a*a)-likelihood(N)))
# Off-diagonal stress in a conformal orthogonal chart, background G12=0.
dx,dy,h,t=z.Reals('dx dy h t')
for name,extra,expected in [('perfect_at_rest',t==0,z.unsat),('shear',t==-2,z.sat)]:
    sol=z.Solver()
    sol.add(dx==0,dy==0,h==1,t==-2*h+2*dx*dy,extra)
    ans=sol.check()
    assert ans==expected
    print(name,ans)
