"""Bare bands to high precision, static square test, harmonic benchmarks."""
from math import sqrt,sin,pi,log,exp,comb
from itertools import product
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
import mpmath as mp
mp.mp.dps=60
N=512
a=4*pi/137.035999206
Z=.90479538  # fixed L=256 in stiff.log
def coeff(t):
    return 2*((N-4)*5/32+4*(3*t*t+9*t+8)/(16*t*(1+t)**3))
def eta(t,z=Z):
    return (a*coeff(t))**2*(1-t*t)**7/(64*z)
t=.5
d=1-t*t
C=coeff(t)
v=a*C
k=1+1/(C*t*d**3)
z1,z2=Z*exp(-.375*log(k)**2),Z**(1/sqrt(k))
print('K/r4 %.10g c/r4 %.10g k %.9f Zlo %.9f Zhi %.9f'%(C,v,k,z1,z2))
for z in (1.,Z,z1,z2):
    fit=brentq(lambda t:eta(t,z)-1,.01,.6)
    print('Z %.9f eta %.10g slope %.10g fit %.10g'%(z,eta(t,z),1/sqrt(eta(t,z)),fit))
assert .90<z1 and eta(t,z1)<.53
for b in [t,1.]:
    q=quad(lambda w:1/(pi*(w*w+b*b)*(w*w+1)**3),0,np.inf,epsabs=1e-12)[0]
    assert abs(q-(3*b*b+9*b+8)/(16*b*(1+b)**3))<1e-12
def ring(r,phi):
    T=np.diag(np.ones(3,dtype=complex),1)
    T[3,0]=np.exp(1j*phi)
    D=np.eye(4)-r*(T+T.T.conj())
    W=(N-4)*np.sqrt(np.linalg.eigvalsh(D)).sum()
    D[0,0]=t*t
    return W+4*np.sqrt(np.linalg.eigvalsh(D)).sum()
angles=[i*mp.pi/4 for i in range(8)]
def band(r,p):
    triples=[]
    for x in angles:
        A=2*r*mp.cos(x+p)
        B=2*r*mp.sin(x+p)
        for y,z in product(angles,repeat=2):
            triples.append((1-A-2*r*(mp.cos(y)+mp.cos(z)),A,B))
    lam=mp.mpf('.25')
    for _ in range(20):
        inv=[1/(b-lam) for b,_,_ in triples]
        den=mp.fsum(i*i for i in inv)
        F=mp.fsum(inv)-N/mp.mpf('.75')
        if abs(F)<mp.mpf('1e-52'): break
        lam-=F/den
    assert 0<lam<min(b for b,_,_ in triples) and abs(F)<mp.mpf('1e-52')
    return lam,mp.fsum(i*i*(A-2*B*B*i) for i,(_,A,B) in zip(inv,triples))/(2*den)
for r in (.01,.025,.05):
    x=mp.mpf(str(r))
    l,curv=band(x,0)
    l2,c2=band(x,mp.pi/4)
    assert abs(l-l2)+abs(curv-c2)<1e-52
    ratio=curv/(64*x**8/d**7)
    loop=(ring(r,pi)-ring(r,0))/(2*C*r**4)
    assert .999<loop<1.1 and 1<ratio<3
    h=r**8/(2*t*d**7)
    c=v*r**4
    print('r',r,'gap %.10g curvature/lead %.10g ring/lead %.9g leak %.9g'%(mp.sqrt(l),ratio,loop,64*(r/d)**7))
    print('h %.8g c %.8g h/c %.8g vmax/c %.8g band/rest %.8g PsRadius/8 %.8g'%(h,c,h/c,16*h*Z/c,2*sqrt(3)*c/t,2*c*137.035999206/(8*t)))
    print('photon peak eV %.8g Ps interval eV %.8g'%(510998.951*2*sqrt(3)*c/t,4.135667696e-15*1233607216.4e6))
for L in (32,64,128):
    s=(2*np.sin(pi*np.arange(L)/L))**2
    w=s[:,None,None]+s[None,:,None]+s[None,None,:]
    w[0,0,0]=np.inf
    G=np.fft.ifftn(1/w).real[:,0,0]
    print('L',L,'pinned1 %.9g work8 %.9g ratio16/8 %.9g'%(G[0]-G[1],G[0]-G[8],(G[0]-G[16])/(G[0]-G[8])))
    for n in (1,2):
        p=2*pi*n/L
        k2=4*sin(4*p)**2/64
        assert abs(s[n]/s[1]-(sin(n*pi/L)/sin(pi/L))**2)<1e-12
        # .025, a pair of counterpropagating photons vs a rest matter pair
        print('n',n,'omega/t %.9g photon %.9g matter %.9g matched quotient %.9g'%(v*.025**4*sqrt(s[n])/t,s[n]/p**2,k2/p**2,k2/s[n]))
# word ball and abelian tag enumeration
points=set()
for origin in (0,1):
    for x,y,z in product(range(-3,4),repeat=3):
        if abs(x)+abs(y)+abs(z)<=3: points.add((x+origin,y,z))
print('double ball',len(points))
assert len(points)==88
for allowed in [(),(3,),(2,)]:
    H=[v for v in product(range(8),repeat=3) if all(x in [0,4] for x in v) and sum(v)//4 in (0,)+allowed]
    assert all(tuple((x+y)%8 for x,y in zip(u,v)) in H for u,v in product(H,repeat=2))
    cw=0; cnt=0
    for v in product(range(-8,9),repeat=3):
        w=tuple(x%8 for x in v)
        n=sum(map(abs,v))
        if w not in H or not 0<n<=8: continue
        assert n==8
        ways=comb(n,abs(v[0]))*comb(n-abs(v[0]),abs(v[1]))
        cw+=ways*v[0]**2
        cnt+=1
    print('multiplicity',N//len(H),'directions',cnt,'curvature weight',cw//2)

# Continuum of momenta in the infinite volume, first octant, normalized axes [0,1].
for n in [64,128,256]:
    x=np.arange(n+1)/n
    s=4*np.sin(pi*x/2)**2
    Y0=s[:-1,None]+s[None,:-1]
    Y1=s[1:,None]+s[None,1:]
    # Integral of squared structure factor on each x bin.
    A=np.diff(8*x+sum(2*(8-j)*np.sin(pi*j*x)/(pi*j) for j in range(1,8)))
    assert min(A)>0 and abs(sum(A)-8)<1e-10
    upper=lower=0
    for i in range(n):
        q=np.clip(2*s[i],Y0,Y1)
        if i==0:q[0,0]=1 # reset below
        top=q/(q+s[i])**1.5
        if i==0: top[0,0]=n*log(1+sqrt(2))
        upper+=A[i]*np.mean(top)
        lower+=A[i]*np.mean(np.minimum(Y0/(Y0+s[i+1])**1.5,Y1/(Y1+s[i+1])**1.5))
    lo=exp(-a*upper/4-.375*log(k)**2)
    hi=exp(-a*lower/4/sqrt(k))
    print('bins',n,'G %.8f %.8f Z %.8f %.8f eta %.8f %.8f'%(lower,upper,lo,hi,eta(t,hi),eta(t,lo)))
assert upper<4.55 and lower>4.1
# Positive scalar model, explicitly keep just one translated sector
D=2*5/32
B=2*(3*t*t+9*t+8)/(16*t*(1+t)**3)
print('single sector min %.8g max %.8g mean %.8g contrast %.8g'%(D,B,C/N,B/D))
