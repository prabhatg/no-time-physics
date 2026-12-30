"""Operational conversion with a fixed blurry loss-prone position measurement. hbar=1."""
from math import pi,sqrt,fsum,log
from cmath import exp
from statistics import NormalDist
K=[-3,-1,0,2,4]
C=[1+.4j,.31j,1-.6j,-.4+.9j,1.2]
C=[x/sqrt(sum(abs(a)**2 for a in C)) for x in C]
m=2.75
def E(k,b):return k*k/(2*m)+b*k**4
def probs(q,t,x,b,N):
    psi=[z*exp(-1j*(E(k+q,b)*t+x*k)) for z,k in zip(C,K)]
    p=[abs(sum(u*exp(2j*pi*j*k/N) for u,k in zip(psi,K)))**2/N for j in range(N)]
    y=[(.74*p[j]+.10*p[j-1]+.10*p[(j+1)%N]+.06/N) * (.75+.03*(j%4)) for j in range(N)]
    assert abs(sum(p)-1)<1e-13 and min(y)>0 and sum(y)<1
    return y+[1-sum(y)]
def fit(q,b,N,h):
    p=probs(0,0,0,b,N)
    def fisher(q,t,x):
        def diff(d):
            l=probs(q,-t*d,-x*d,b,N)
            r=probs(q,t*d,x*d,b,N)
            return [(a-c)/(2*d) for a,c in zip(r,l)]
        return fsum(((4*u-v)/3)**2/z for u,v,z in zip(diff(h/2),diff(h),p))
    X=fisher(0,0,1)
    T,L,R=[fisher(z,1,0) for z in (0,-q,q)]
    D=(L+R)/2-T
    A=fsum(abs(z)**2*((E(k+q,b)+E(k-q,b))/2-E(k,b)) for z,k in zip(C,K))
    return X,T,L,R,D,A,2*A*X/D,(R-L)**2/(16*T*D)
print("beta bins q X T0 T- T+ D even_energy inferred_mass odd_fraction")
for b in (0,.001):
    for n in (19,32):
        for q in (1,2,3):
            a=fit(q,b,n,2e-5)
            r=fit(q,b,n,1e-5)
            assert max(abs(x-y)/max(1,abs(y)) for x,y in zip(a,r))<1e-8
            if b==0:assert abs(r[-2]-m)<1e-8 and r[-1]<=1
            else:assert abs(r[-2]-m)>.05
            print(b,n,q,*('%.7g'%x for x in r))
# Quadrature cat, k=p=q=m=1. Estimate phase from two Bernoulli settings.
# Predicted angular frequency 2, quartic beta adds 16 beta. Reference contrast known.
N=NormalDist()
for c in (1,.8,.5):
    from math import sin,ceil
    t=.5
    delta=c*sin(.08*t)/2
    n=ceil(((N.inv_cdf(.995)+N.inv_cdf(.90))*.5/delta)**2)
    print('contrast',c,'beta=.005 deltaP %.8g approx n per test at 1%% two-sided 90%% power'%delta,n)
