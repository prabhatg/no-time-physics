"""Conditional order, noise and pulse transfer. Dimensionless."""
import hashlib
from pathlib import Path
import numpy as np
from scipy.stats import beta
from flint import arb as R,ctx

ctx.prec=160
print("plan",hashlib.sha256(Path(__file__).with_name("orderplan.md").read_bytes()).hexdigest())
edge=R(".64")*R(".8")*R("1.05")/R(".78")
deficit=edge**4/90
assert edge/R(".90")<R.pi()/4
print("max phase, inverse-speed-squared deficit, speed bias ceiling",*(x.str(11) for x in (edge,deficit,1/(1-deficit).sqrt()-1)))
N=4096
rng=np.random.default_rng(376380)
uni=rng.uniform
v=uni(.78,.86,N)
w=uni(.60,.64,N)
d=uni(.64,.80,(N,3))
span=uni(1.05,1.15,(N,3))
delay=uni(.02,.15,N)
X=np.array([.8,.15,.05])
H=np.array([.5,.5,0.])

def count(t,B):
    return rng.poisson(B*np.asarray(t)**4).astype(float)

def geometry(B,a,b):
    T=2*np.pi*a/w
    period=count(T/10,B)
    ref=count(np.ones(N),B)
    A=count(span*b,B)
    S=count(b*np.sqrt(span**2-d**2),B)
    W=count(np.ones(N),B)
    return period,ref,A,S,W

def read(z):
    p,r,A,S,W=z
    T=10*(p/r)**.25
    distances=np.sqrt((np.sqrt(A)-np.sqrt(S))/np.sqrt(W[:,None]))
    return T,distances

def gram(c,M):
    # X,Y unit circular complex normals. Y=cX+sZ before station gains.
    L=rng.gamma(M,1,size=c.shape)
    z=(rng.standard_normal(c.shape)+1j*rng.standard_normal(c.shape))/np.sqrt(2)
    residual=rng.gamma(M-1,1,size=c.shape)
    s=np.sqrt(np.maximum(0,1-c*c))
    along=c*np.sqrt(L)+s*z
    g=uni(.5,2,c.shape)
    h=uni(.5,2,c.shape)
    phase=uni(-np.pi,np.pi,c.shape)
    return (g*g*L,h*h*(abs(along)**2+s*s*residual),
            g*h*np.exp(1j*phase)*np.sqrt(L)*along)

def predict(times,dist,g):
    P,Q,Rxy=g
    coh=np.minimum(1,abs(Rxy)/np.sqrt(P*Q))
    x=2*np.pi*dist/times[:,None]
    q=(16*(1-coh[0])-(1-coh[1]))/6
    speed=np.sum(q/x**2,axis=1)**(-.5)
    echoes=2*dist[:,0]/speed
    # Positive first lobe. Bisection is a separate angular assumption.
    lo=np.zeros(N);hi=np.full(N,np.pi)
    for _ in range(45):
        mid=(lo+hi)/2
        right=np.sinc(mid/np.pi)>coh[0,:,0]
        lo,hi=np.where(right,mid,lo),np.where(right,hi,mid)
    return speed,echoes,x[:,0]/((lo+hi)/2)

def echo(B,b,s=1,extra=0):
    t=2*b*d[:,0]/(s*v)
    near=count(t+delay,B)
    far=count(2*t+delay+extra,B)
    unit=count(np.ones(N),B)
    return (far/unit)**.25-(near/unit)**.25

def ok(x,y,e=.01):
    return np.isfinite(x)&np.isfinite(y)&(np.abs(x/y-1)<=e)

def interval(n):
    p=.025/300
    lo=beta.ppf(p,n,N-n+1) if n else 0.
    hi=beta.ppf(1-p,n+1,N-n) if n<N else 1.
    return f"{n}[{lo:.6f},{hi:.6f}]"

print("B M a b field | time distance speed echo joint classify x-only-speed extra-latency-echo tilted-echo")
np.seterr(divide='ignore',invalid='ignore')
for B,M in [(10**4,64),(10**6,4096),(10**8,262144)]:
    for a,b in [(1,1),(1.04,1),(1,1.05),(1.04,1.05)]:
        for tag,weights in [('iso',None),('axial',X),('plane',H)]:
            T,D=read(geometry(B,a,b))
            t0,d0=read(geometry(B,1,1))
            change=((T/t0>1.02)==(a>1))&((D[:,0]/d0[:,0]>1.025)==(b>1))
            change &= np.isfinite(T/t0)&np.isfinite(D[:,0]/d0[:,0])
            x=(w/a/v)[:,None]*d*b
            phase=np.stack((x,2*x))
            c=np.sinc(phase/np.pi) if weights is None else 1-weights*(1-np.cos(phase))
            velocity,y,naive=predict(T,D,gram(c,M))
            # Return data generated only after the forecast.
            time=ok(T,2*np.pi*a/w,.005)
            length=ok(D,d*b,.005).all(axis=1)
            speed=ok(velocity,v)
            pulse=ok(y,echo(B,b))
            results=[time,length,speed,pulse,time&length&speed&pulse,change,
                     ok(naive,v),ok(y,echo(B,b,extra=.10))]
            if tag=='plane':results+=[ok(y,echo(B,b,s=.90))]
            print(B,M,a,b,tag,*[interval(int(r.sum())) for r in results])

# Verify station phase compensation for tilted plane at arbitrary geometry.
ratio=.9
axes=np.eye(3)
directions=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0]])
rays=ratio*directions+np.array([0,0,np.sqrt(1-ratio**2)])
P=np.vstack((np.zeros(3),axes*d[0],2*axes*d[0],np.array([.27,-.19,.47])))
base=np.exp(1j*w[0]/v[0]*(directions@P.T))
new=np.exp(1j*w[0]/v[0]/ratio*(rays@P.T))
g=np.exp(-1j*w[0]/v[0]/ratio*np.sqrt(1-ratio**2)*P[:,2])
assert np.max(abs(base-new*g))<1e-13
print("full amplitude witness: agreement <1e-13")
for a,b in [(1.04,1),(1,1.05),(1.04,1.05)]:
    assert np.max(abs(w[:,None]/a*d*b/(v[:,None]*b/a)-w[:,None]*d/v[:,None]))<1e-13
    assert np.max(abs((span*b)**4*b**-4-span**4))<1e-13
    assert np.max(abs(((w**-1)*a)**4*a**-4-w**-4))<1e-13
    print("mean-law witness",a,b,"agreement <1e-13")
# Exploratory. Reverse all illumination directions with stable complex gains.
phase=np.stack((x,2*x)) # last a,b setting
base_c=1-H*(1-np.cos(phase))
tilt_c=base_c*np.exp(1j*phase*np.array([0,0,np.sqrt(1-ratio**2)/ratio]))
det=np.exp(1j*uni(-np.pi,np.pi,phase.shape))
plus=tilt_c*det
minus=tilt_c.conj()*det
fixed=np.sqrt(plus*minus.conj()).real
assert np.max(abs(fixed-tilt_c.real))<1e-13
def wave_speed(c,phase):
    return np.sum((16*(1-c[0])-(1-c[1]))/(6*(phase[0]*v[:,None])**2),axis=1)**(-.5)
rec=wave_speed(fixed,phase)
print("reversed tilted, corrected speed max rel error %.8f"%np.max(abs(rec/(ratio*v)-1)))
assert np.max(abs(rec/(ratio*v)-1))<.002
mimic=np.sqrt(plus*(minus*np.exp(2j*np.angle(tilt_c))).conj()).real
assert np.max(abs(mimic-base_c))<1e-13
print("reversal-dependent gain restores imitation to <1e-13")
