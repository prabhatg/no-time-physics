"""Independent phase pilot and spatial samples. Clocks are also tested separately."""
import numpy as np
from scipy.stats import beta
from scipy.special import sici
from scipy.integrate import quad
from math import sqrt,pi
rng=np.random.default_rng(360128)
T=2048
alpha=.05/24
p=(.5**2-.25**2)**2
k=65536
def counts(N):
    a,b=rng.multinomial(N,[p,p,1-2*p],size=(2,3,T)).transpose(3,0,1,2)[:2]
    # Cache intervals at the distinct observed counts.
    x,z=np.unique(np.stack((a,b)),return_inverse=True)
    def edge(t,y,u):
        return np.sqrt(np.where(y,beta.ppf(t,x+u,N-x+1-u),u))
    i,j=edge(alpha,x>0,0)[z]
    I,J=edge(1-alpha,x<N,1)[z]
    h=(1+np.sqrt(a/N)-np.sqrt(b/N))/2
    R=np.sqrt(np.maximum(0,h**2-np.sqrt(a/N)))
    r=np.sqrt(np.maximum(0,((1+I-J)/2)**2-I))
    s=np.sqrt(np.maximum(0,((1+i-j)/2)**2-i))
    return r,s,np.sqrt(np.mean((R/.25-1)**2))
def infer(low,high,d,f):
    # d is the measured unwrapped change of the central beat.
    delta=d/k
    err=.002/k+.025e-6
    left=delta-err
    right=delta+err
    lo=np.full((3,T),-1.);hi=-lo
    good=np.ones(T,dtype=bool)
    for idx,n in enumerate([1,64]):
        # Ignore h precision. Only 0<=h<=1 is needed for the beat.
        l=n*np.minimum(0,left)-f[idx]-.002
        u=n*np.maximum(0,right)-f[idx]+.002
        a=n*(1+left)*low[idx]
        b=n*(1+right)*high[idx]
        good&=(a>0).all(axis=0)
        a=np.maximum(1e-15,a);b=np.maximum(1e-15,b)
        # f+j = n*(delta*h-q*rad*b_i) + readout error
        jmin=np.ceil(l-np.maximum(hi*a,hi*b))
        jmax=np.floor(u-np.minimum(lo*a,lo*b))
        good&=(jmin<=jmax).all(axis=0)
        lo=np.maximum(lo,np.minimum((l-jmax)/a,(l-jmax)/b))
        hi=np.minimum(hi,np.maximum((u-jmin)/a,(u-jmin)/b))
        good&=(lo<=hi).all(axis=0)
    max2=(np.maximum(abs(lo),abs(hi))**2).sum(axis=0)
    min2=(np.maximum(0,np.maximum(lo,-hi))**2).sum(axis=0)
    return (1+left)*np.sqrt(np.maximum(0,1-max2)), (1+right)*np.sqrt(np.maximum(0,1-min2)),good
print('N clock_ref_RMS clock_pump_RMS radius_RMS  pass fail undecided [rest, tilt, alias, drift]')
for exp in range(8,21,2):
    N=2**exp
    low,high,rad=counts(N)
    u=rng.uniform(-.001,.001,(2,T))
    noise=rng.uniform(-.002,.002,(2,3,T))
    scores=[]
    for delta,slopes,target in [(0,[0,0,0],True),(0,[.0016,0,0],False),
                                (0,[0,0,1/16],False),(1e-6,[0,0,0],False)]:
        d=k*delta+u[1]-u[0]
        n=np.array([1,64])[:,None,None]
        f=(n*(delta*.5-(1+delta)*.25*np.array(slopes)[None,:,None])+noise+.5)%1-.5
        a,b,good=infer(low,high,d,f)
        within=good&(a>=1-.2e-6)&(b<=1+.2e-6)
        outside=good&((b<1-.675e-6)|(a>1+.675e-6))
        scores.extend([sum(within if target else outside),sum(outside if target else within),T-sum(within|outside)])
    clocks=(rng.binomial(N,.25**4,(2,T))/N)**.25
    print(N,*('%.8g'%x for x in [*np.sqrt(np.mean((clocks/.25-1)**2,axis=1)),rad]),*scores)
def rect(x):return np.sinc(x)**2
def window(x):
    if abs(x)==1:return 1/6
    return (2/3)*rect(x)/(1-x*x)**2
L=2**23
A=L*.475e-6
B=L*.875e-6
def int0(fun,y):
    return quad(fun,0,y,epsabs=1e-13,epsrel=1e-13,points=[1] if y>1 else None)[0]
print('L A B',L,A,B)
for f in [rect,window]:
    tail=1-int0(f,A)-int0(f,B)
    bound=2/(pi*pi*A) if f is rect else 4/(15*pi*pi*A**5*(1-1/A**2)**2)
    assert tail < bound
    print(f.__name__,'tail bound','%.12g %.12g'%(tail,bound))
print('TV lower bound vs flat s, central half cycle bin',2*int0(window,.5)-1/(L*1.35e-6))
print('one cycle error ppm',1e6/k)
print('independent-count ratio leading events each at 95% .2ppm',1.96**2*2*(1-.25**4)/(16*.25**4*(.2e-6)**2))
p2=(.5**2-.125**2)**2
print('density ratios in/out',p/p2,(1-2*p)/(1-2*p2))
print('true and apparent ppm',*((sqrt(1-x*x)-1)*1e6 for x in [.0016,.0008]))
print('duration in model units',L*pi)

# Exploratory loading after the pulse-envelope calculation.
# Direct real-energy matrix inversion using the 0359 bubble conventions.
from scipy.linalg import eigh
from scipy.special import roots_legendre
def transfer():
    v=np.exp(-1)*(781/840-pi/30)/45
    _,U=eigh([[1+v,-1],[-1,1]],[[1,-.25],[-.25,1.0625]])
    l,h=U[0]**2
    H=np.arange(1,7)*(-1.)**np.arange(6)
    V=np.hstack([np.eye(6),np.eye(6)-2*np.outer(H,H)/(H@H)])/sqrt(2)
    V[1:]+=np.outer([l,sqrt(l*h),h,1,1],V[0])
    m=np.array([4,5,6,7,8,5,8,7,6,5,4,7])
    return m,m*V[0],m*V[1:4]
m,F,Y=transfer()
ml,mh=.0656413936337,1.25114250128
a,b=np.array([ml,ml,mh])**2,np.array([ml,mh,mh])**2
w0=np.array([np.log(x) if x==y else (x*np.log(x)-y*np.log(y))/(x-y)-1 for x,y in zip(a,b)])
t0,q0=roots_legendre(96)
t0=(1+t0)/2
def pol(s):
    # Combine the two real cuts and the closed heavy channel.
    d=(s+b[:2]-a[:2])/s
    r=np.sqrt(d**2-4*b[:2]/s)
    def H(y):return (1-y)*np.log(1-y)+y*np.log(y)-1
    o=w0[:2]-np.log(s)-H((d+r)/2)-H((d-r)/2)+1j*pi*r
    return np.r_[o,-.5*q0@np.log1p(-s*t0*(1-t0)/a[2])]/(16*pi*pi)
def pump(s):return 2/(6-s-1j*sqrt(s*(12-s)))
def device(scale):
    gp=2.7e-6/pump(4).imag
    f=(np.exp(-1)*29/94.5)**2*np.array([1,2*scale**2,1])
    def wall(s):return np.diag(m*m-s)-Y.T@np.diag(f*pol(s))@Y
    bare=4+(.01*F@np.linalg.solve(wall(4),F)+gp*pump(4)).real
    def scatter(s):
        W=np.zeros((13,3))
        W[0,0]=sqrt(gp*pump(s).imag)
        W[1:,1:]=Y[:2].T*np.sqrt(f[:2]*pol(s).imag[:2])
        D=np.empty((13,13),complex)
        D[0,0]=bare-s-gp*pump(s)
        D[1:,1:]=wall(s)
        D[0,1:]=D[1:,0]=-.1*F
        S=np.eye(3)+2j*W.T@np.linalg.solve(D,W)
        assert abs(S@S.conj().T-np.eye(3)).max()<1e-10
        return np.r_[1-abs(S.diagonal())**2,abs(S[1:,0])**2]
    return scatter
def packet(scatter,x,n):
    u,d=roots_legendre(n)
    u*=12
    w=12*d*np.array([window(j) for j in u])
    prob=w@np.array([scatter(4*(1+x+j/L)**2) for j in u])/w.sum()
    p,l,m,a,b=prob
    assert abs(b/(a+b)-.5-(m-l)/(2*p))<1e-9
    return np.r_[p,l,m,b/(a+b)]
print('taper at 12, discarded mass bound',4/(15*pi*pi*12**5*(1-1/144)**2))
for scale in [1,2]:
    S=device(scale)
    for offset in [0,-.2e-6,.2e-6,1/k]:
        block=packet(S,offset,192)
        tight=packet(S,offset,384)
        assert abs(block-tight).max()<1e-8
        print('coupling offset_ppm dP dL dM B',scale,offset*1e6,*('%.9g'%j for j in tight))
sigt=sqrt(1/12-5/(8*pi*pi))
print('shift limit for TV .001',.001/(2*pi*L*sigt))
print('beat cycles for relative error .001 TV',np.ceil(.002*2*pi*L*sigt/.001))
print('timing errors hiding tilt in cycles',.0016*.25,.0016*16)
