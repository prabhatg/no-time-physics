"""Dimensionless lattice witnesses. Composition and energies, signed transfer and errors."""
from fractions import Fraction as F
from math import sin, cos, pi, sqrt
from cmath import exp
from statistics import NormalDist

def w(k):
    return 4*sin(k/2)**2

def f(x):
    return x*(1-x/3)**2

a = F(8,45)
q = F(5,9)
h = F(1,5)
assert q-2*a==h and q+2*a==F(41,45)
assert f(F(0))==f(F(3))==0 and f(F(1))==f(F(4))==F(4,9)
print('Q, H, exchange upper, exchange lower, diagonal pair',q,h,q+2*a,q-2*a,q-2*a)
print('max exchange change',a*f(F(4)))

# lower, upper energies and lower mobile fraction
def bands(k,delta=0.,kind='Q'):
    x=w(k)
    av=10+5*x/18
    d=delta/2+2*x/9
    v=float(a)*f(x)
    if kind=='D': av-=v
    g=1+v if kind=='E' else 1.
    r=sqrt(d*d+g*g)
    return av-r,av+r,(1-d/r)/2

for delta in (-8,-1,0,1,8):
    for k in (0,2*pi/3,-2*pi/3):
        for mode in ('E','D'):
            assert bands(k,delta)==bands(k,delta,mode)
            # w'(k) f'(w(k))=0
            assert abs(2*sin(k)*(1-w(k)/3)*(1-w(k)))<1e-14
print('30 detuning, mode and momentum controls passed')

# Rationalize the square root difference to avoid cancellation.
def apparent(k,kind):
    x=w(k)
    v=float(a)*f(x)
    g=1+v if kind=='E' else 1.
    b=4*x*x/81+(v*(2+v) if kind=='E' else 0.)
    r=b/(1+sqrt(1+b))
    t=5*x/18-(v if kind=='D' else 0.)
    return tuple(2*(t+s*r)/(k*k) for s in (-1,1))

print('k Qlower Qupper Elower Eupper Dlower Dupper')
for k in (.2,.1,.05,.01,.0001):
    row=[x for mode in ('Q','E','D') for x in apparent(k,mode)]
    print('%.4f'%k,*['%.9f'%x for x in row])
    if k>1.e-3:
        for i,mode in enumerate(('Q','E','D')):
            direct=bands(k,kind=mode)
            for j in range(2):
                assert abs(2*(direct[j]-9-2*j)/k**2-row[2*i+j])<1e-8
for val,exact in zip(row,(q,q,h,q+2*a,h,h)):
    assert abs(val-float(exact))<1e-8
# A fourth-order discriminator separating the two lower-branch imitations.
k=.2
sep=abs(bands(k,kind='D')[0]-bands(k,kind='E')[0])
crit=NormalDist().inv_cdf(1-.05/6)+NormalDist().inv_cdf(.9)
print('E vs D lower energy gap at .2 %.10g, design sigma %.10g'%(sep,sep/crit))
print('Q vs E lower curvature design sigma %.10g'%(float(2*a)/crit))

# Location probes, exact cyclic lattice with N > 2. Moment generator g exp(-i L k)
# from input C to output X. Compare the projected resolvent block at E=8.
N=41
def response(L):
    ans=[]
    for n in range(N):
        s=0j
        for j in range(N):
            k=2*pi*j/N
            C=10+w(k)/2
            X=10+w(k)/18
            s+=exp(1j*k*n)*exp(-1j*k*L)/((8-C)*(8-X)-1)
        ans.append(s/N)
    return ans
ref=response(0)
for L in (-1,0,1):
    obs=response(L)
    assert max(abs(v-ref[(n-L)%N]) for n,v in enumerate(obs))<1e-12
    assert max(range(N),key=lambda i: abs(obs[i]))==L%N
    print('conversion displacement %d response at 0 %.9f response at 1 %.9f'%(L,obs[0].real,obs[1].real))

p=F(1,5)
assert abs(bands(0,1.5,'D')[2]-float(p))<1e-14
D=p+(1-p)/9-2*a
H=1/(p+9*(1-p))
assert D==F(-1,15) and H==F(5,37)
print('detuned p,D,H',p,D,H)
for p in (F(0),F(1,5),F(1,2),F(1)):
    u=1-p
    for m,n in [(1,9),(9,1),(1,1)]:
        M=p*m+u*n
        assert p/m+u/n-1/M==p*u*(m-n)**2/(m*n*M)
        for c,x in [(1,5),(1,1),(m,n)]:
            assert p*c*c/m+u*x*x/n-(p*c+u*x)**2/M==p*u*(n*c-m*x)**2/(m*n*M)
print('12 gap controls and 36 momentum partition witnesses passed')
