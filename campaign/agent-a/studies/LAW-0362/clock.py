"""Observer uses two streams of order fractions and three unwrapped phases."""
import numpy as np
from scipy.special import betaincinv

H=512
D=.002
Ntrial=2048
rng=np.random.default_rng(362901)
def enclose(k,N):
    return (np.where(k==0,0.,betaincinv(k,N-k+1,.0125))**.25,
            np.where(k==N,1.,betaincinv(k+1,N-k,.9875))**.25)

def read(N,n1,n2,U,V,W):
    a,b=enclose(n1,N)
    c,d=enclose(n2,N)
    assert np.min(U)>D and np.min(V)>D and np.min(a)>0 and np.min(c)>0
    low=2*np.sqrt((U-D)*(V-D))/(H*b)
    high=2*np.sqrt((U+D)*(V+D))/(H*a)
    ql=(U+V-2*D)/(H*b);qh=(U+V+2*D)/(H*a)
    wl=(W-D)/(H*d);wh=(W+D)/(H*c)
    consistent=(wh>=ql)&(qh>=wl)
    p=(n1/N)**.25
    t=(n2/N)**.25
    E=2*np.sqrt(U*V)/(H*p)
    q=W/(H*t)
    k=(V-U)/(H*p)
    bad=q**2-k**2
    return low,high,consistent,E,q,bad,wl,wh,p,t

def generate(m,g,N,delay):
    q=m*g;k=m*np.sqrt(g*g-1)
    T=.75*H; L=(T-delay)/2
    U=m*m/(q+k)*L+q*delay
    V=(q+k)*L
    W=q*.8*H
    assert abs((U+V)/(H*.75)-q)<1.e-10
    n1=rng.binomial(N,.75**4,Ntrial)
    n2=rng.binomial(N,.8**4,Ntrial)
    # The common reflection phase error enters the two legs with opposite signs.
    i,j,k0,u,v=rng.uniform(-D/2,D/2,(5,Ntrial))
    return read(N,n1,n2,U+j-i,V+k0-j,W+v-u)

def rms(v):return np.sqrt(np.mean(v*v))

print("N m gamma delay RMS_r% RMS_t% RMS_q% RMS_fold% subtract_bad subtract_off qualified wrong inconsistent threshold_unresolved uncovered qualified_wrong")
for N in (10**5,10**6,10**7):
    for m in (2.5,3.5,5.,10.,3.401):
        for g in (1,2,20):
            for delay in ([0.,.001] if g==20 and N==10**7 else [0.]):
                l,h,ok,E,q,r,wl,wh,p,t=generate(m,g,N,delay)
                assert np.all(h>l)
                known=(l>2)&((l>3.4)|(h<3.4))
                right=(l>3.4)==(m>3.4)
                interval=(l>=.995*m)&(h<=1.005*m)
                counts=[np.sum(z) for z in (r<=0,abs(np.sqrt(r.clip(min=0))/m-1)>.005,ok&interval&known,ok&known&~right,~ok,~known,(l>m)|(h<m)|(wl>m*g)|(wh<m*g),ok&interval&known&~right)]
                print(N,m,g,delay,*("%.6f"%(100*rms(z-1)) for z in (p/.75,t/.8,q/(m*g),E/m)),*counts)
print("identical observations, different true thresholds")
q=3.401*20;k=3.401*np.sqrt(20**2-1)
h=.15
print("transverse shift",h,"apparent mass",3.401,"true mass",np.sqrt(q*q-k*k-h*h))
for m in (2.5,3.399,3.5):
    g=20
    q=m*g; k=m*np.sqrt(g*g-1)
    L=.75*H/2
    delta=.001
    apparent_k=k-(q+k)*delta/(2*L)
    apparent_m=np.sqrt(q**2-apparent_k**2)
    print("delay",m,apparent_m,"relative bias",apparent_m/m-1)
    assert abs((q-apparent_k)*L-((q-k)*(L-delta/2)+q*delta))<1.e-10
# A common scale change of both hidden lengths with compensated density
for x in (.75,.8):
    stretch=1.01
    rho=stretch**(-4)
    outside=(1-x**4)/(1-(x*stretch)**4)
    assert abs((x*stretch)**4*rho-x**4)<1e-12
    print("density inside, outside, unbiased mass vs true",rho,outside,3.401,3.401/stretch)

# Exploratory delayed-transponder repair. Read field phase at receipt and release.
print('delayed transponder m, qualified above, qualified below, unresolved, RMS%, uncovered')
for m in (2.5,3.399,3.401,3.5):
    g=20.; q=m*g; k=m*np.sqrt(g*g-1)
    delta=.001
    T=.75*H
    R=(T-delta)/2
    i,j,l,o=rng.uniform(-D/2,D/2,(4,Ntrial))
    U=(q-k)*R+(j-i)
    V=(q+k)*R+(o-l)
    B=q*delta+(l-j)
    y=rng.binomial(10**7,.75**4,Ntrial)
    tl,th=[a*H for a in enclose(y,10**7)]
    A=U+V+B
    # 2 sqrt(UV)/(U+V) rises with U and falls with V when U<V
    def geom(U,V):return 2*np.sqrt(U*V)/(U+V)
    assert np.max(U+D)<np.min(V-D)
    L=(A-D)/th*geom(U-D,V+D)
    Bnd=(A+D)/tl*geom(U+D,V-D)
    point=A/(H*(y/10**7)**.25)*geom(U,V)
    print(m,sum(L>3.4),sum(Bnd<3.4),sum((Bnd>=3.4)&(L<=3.4)),round(float(rms(point/m-1)*100),6),sum((L>m)|(Bnd<m)))
