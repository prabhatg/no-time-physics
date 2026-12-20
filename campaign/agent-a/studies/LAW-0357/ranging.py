"""Moving markers. Geometry enters the joint-count generator, not the inverse."""
from functools import lru_cache
from math import sqrt
from itertools import combinations
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.stats import binom
R=128
sizes=(16384,65536,262144,1048576)
O=(0.,0.);B=(1.,0.);C=(.367,0.)
end=.425
cases=[((.6,.6),(.6,.6)),((.8,.8),(.4,.4)),((.95,.95),)*2,((.9983,.9983),)*2,((.25,.95),)*2]

def overlap(u,v,s):
    if s==0:return min(u,v)**2
    a=u+v+s
    l=2*u*v/(a+sqrt(max(0.,a*a-4*u*v)))
    return l*l*(1+2*l*s/(u*v-l*l))

def causal(a,b):return b[0]-a[0]>=abs(b[1]-a[1])

@lru_cache(None)
def volume(L,U):
    # Numerical t integral of axial intersections, with analytic transverse area.
    pts=L+U
    def section(t):
        spheres=[(x,abs(t-r)) for r,x in pts]
        lo=max(x-h for x,h in spheres);hi=min(x+h for x,h in spheres)
        if hi<=lo:return 0.
        cuts=[lo,hi]
        for (x,r),(y,s) in combinations(spheres,2):
            if x==y:continue
            i=(s*s-r*r+x*x-y*y)/(2*(x-y))
            if lo<i<hi:cuts.append(i)
        cuts.sort()
        a=0.
        for l,h in zip(cuts,cuts[1:]):
            m=(l+h)/2
            a+=(h-l)*(min(r*r-(m-x)**2 for x,r in spheres)-(h-l)**2/12)
        return 24*a
    # Cone apex minima/maxima supply exact t limits including narrow intersections.
    t0=(max(t+x for t,x in L)+max(t-x for t,x in L))/2
    t1=(min(t+x for t,x in U)+min(t-x for t,x in U))/2
    if t1<=t0:return 0.
    val,err=quad(section,t0,t1,epsabs=2e-14,epsrel=5e-13,limit=250)
    assert err<1e-10
    return val

def intersect(edges):
    L={i for i,j in edges}
    U={j for i,j in edges}
    if any(i==j or not causal(i,j) for i in L for j in U):return 0.
    lower=tuple(sorted(i for i in L if not any(causal(i,j) for j in L-{i})))
    upper=tuple(sorted(i for i in U if not any(causal(j,i) for j in U-{i})))
    return volume(lower,upper)

def law(pair,echo=False):
    edges=[(C,B)];tracks=[]
    for sign,(u,v) in zip((1,-1),pair):
        mid=(end/2,sign*u*end/2)
        E=(end,sign*(u+v)*end/2)
        assert not causal(E,C) and not causal(C,E)
        edges.extend([(O,E),(O,mid),(mid,E),(E,B)])
        tracks.append(E)
    if echo:
        xx=tracks[0][1]
        edges.extend([((end-xx,0.),B),(O,(end+xx,0.))])
    m=len(edges);state=np.arange(2**m)
    W=((state[:,None]>>np.arange(m))&1)
    f=np.array([1.]+[intersect([edges[i] for i in np.flatnonzero(row)]) for row in W[1:]])
    for j in range(m):
        target=state[(state&(1<<j))==0]
        f[target]-=f[target+(1<<j)]
    assert min(f)>-1e-10 and abs(sum(f)-1)<1e-9
    f=np.maximum(f,0.)
    f/=sum(f)
    W=np.column_stack((W,W[:,0]*W[:,4],W[:,0]*W[:,8]))
    actual=f@W
    expected=[((i[0]-j[0])**2-(i[1]-j[1])**2)**2 for i,j in edges]
    for j,E in enumerate(tracks):
        expected.append(overlap(sqrt(expected[0]),sqrt(expected[4+4*j]),E[1]**2-(E[0]-C[0])**2))
    assert max(abs(actual-expected))<2e-8
    keep=f>1e-13
    return f[keep]/sum(f[keep]),W[keep],state[keep]

def infer(row,i):
    # Readings are count ratios alone. Separate past detector and future detector.
    a,b,c,z=row[1+4*i:5+4*i]
    tau=a**.25 if a>0 else np.nan
    path=b**.25+c**.25 if b>0 and c>0 else np.nan
    r=t=speed=lorentz=np.nan
    h=row[9+i];w=row[0]
    if 0<h<min(z,w):
        u,v=sqrt(z),sqrt(w)
        if overlap(u,v,1)<h:
            s=brentq(lambda s:overlap(u,v,s)-h,0.,1.,xtol=1.e-14)
            t0=1-sqrt(v)
            t=1-(u+v+s)/(2*sqrt(v))
            r=sqrt(s+(t-t0)**2)
            if 0<r<t<1:
                speed=r/t
                if t>=tau:lorentz=t/tau
            else:r=t=np.nan
    return np.array([tau,path,t,r,speed,lorentz])

def target(v):
    speed=sum(v)/2
    gamma=1/sqrt(1-speed*speed)
    path=end*(sqrt(1-v[0]**2)+sqrt(1-v[1]**2))/2
    return np.array([end/gamma,path,end,end*speed,speed,gamma])

def wilson(n):
    z=1.95996398454
    c=(n+z*z/2)/(R+z*z);h=z*sqrt(n*(R-n)/R+z*z/4)/(R+z*z)
    return c-h,c+h

cut=max(i for i in range(R) if binom.cdf(i,R,.9)<=.025)
print('success cutoff size power',cut,'%.8g %.8g'%(binom.cdf(cut,R,.9),binom.cdf(cut,R,.75)))
print('case N instrument jointMissing jointSuccess WilsonLo WilsonHi RMSpositive RMSnegative')
for j,pair in enumerate(cases):
    f,W,bits=law(pair);T=np.array([target(v) for v in pair])
    for i in [0,1]:
        assert max(abs(infer(f@W,i)/T[i]-1))<1e-6
    for n in sizes:
        gen=np.random.default_rng(35720000+10000000*j+n)
        draws=gen.multinomial(n,f,size=R)
        if j==3:
            if n==sizes[0]:saved={};init=f,bits
            saved[n]=draws
        samples=draws@W/n
        meas=np.array([[infer(row,i) for i in (0,1)] for row in samples])
        err=meas/T-1
        for k,label in enumerate(['chord','path','time','radius','speed','dilation']):
            h=err[:,:,k]
            y=(abs(h)<=.15).all(axis=1).sum()
            rms=np.sqrt((np.nan_to_num(h,nan=1.)**2).mean(axis=0))
            print(j,n,label,(~np.isfinite(h)).any(axis=1).sum(),y,*('%.7g'%x for x in (*wilson(y),*rms)))
        if j in [0,4]:
            a=meas[:,0,1]/meas[:,0,0]
            good=np.isfinite(a)
            c=np.sum(good&((a<.9) if j==4 else (a>=.9)))
            print(j,n,'kink',sum(~good),c,*('%.7g'%x for x in (*wilson(c),T[0,1]/T[0,0])))
print('ultrafast exact one-track probabilities, chord only')
p=target((.9983,.9983))[0]**4
for n in (65536,1048576,16777216,67108864):
    lo=max(1,int(np.ceil(.85**4*p*n)));hi=int(np.floor(1.15**4*p*n))
    print(n,*('%.8g'%x for x in (p*n,binom.pmf(0,n,p),binom.cdf(hi,n,p)-binom.cdf(lo-1,n,p))))
print('exploratory exact two-way echo, positive arm')
fa,wa,abits=law(cases[3],True)
f,bits=init
assert np.max(abs(np.bincount(abits%512,weights=fa,minlength=512)[bits]-f))<1e-10
b=.9983;u=end*(1-b);v=end*(1+b)
T=np.array([sqrt(u*v),(v-u)/2,(v-u)/(2*sqrt(u*v))])
def echo(u,v):
    if 0<u<v<1:
        return np.array([sqrt(u*v),(v-u)/2,(v-u)/(2*sqrt(u*v))])
    return np.full(3,np.nan)
for n,data in saved.items():
    gen=np.random.default_rng(35791000+n)
    extra=np.zeros((R,2))
    for k,key in enumerate(bits):
        sel=abits%512==key
        a=fa[sel]/sum(fa[sel])
        for h,total in enumerate(data[:,k]):
            extra[h]+=gen.multinomial(total,a)@wa[sel,9:11]
    meas=np.array([echo(1-(s/n)**.25,(t/n)**.25) for s,t in extra])
    for k,name in enumerate(['echoChord','echoRadius','echoProperSpeed']):
        y=meas[:,k]/T[k]-1
        hit=sum(abs(y)<=.15)
        print(n,name,sum(~np.isfinite(y)),hit,*('%.7g'%x for x in (*wilson(hit),sqrt(np.mean(np.nan_to_num(y,nan=1.)**2)))))
print('earlier send by .00025 effective host time, ratios')
print(*('%.7g'%v for v in echo(u-.00025,v)/T))
