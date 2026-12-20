"""Independent spectral response, with exact short-ring gate coefficients."""
import numpy as np
from fractions import Fraction as F
from math import comb,exp,sqrt,log,pi
from scipy.optimize import brentq
def p(k):return F(min(4,k+1),k+1)
def weights(L,J):
    N=8*L
    d=list(map(p,range(193+J)))
    a=[]
    for j in range(J+1):
        prob=(1-1/L)**(N-j)
        mean=0.
        for k in range(193):
            mean+=prob*float(d[k])
            prob*=(N-j-k)/((L-1)*(k+1))
        a.append(float(F(comb(N,j),L**j))*mean**2)
        d=[y-x for x,y in zip(d,d[1:])]
    return np.array(a)
def poisson(l):
    w=exp(-l)
    a=b=c=e=0.
    for k in range(260):
        v=float(p(k))
        a+=w*v
        b+=w*v*v
        c+=w*v*(k-l)
        e+=w*float(p(k+2)-2*p(k+1)+p(k))
        w*=l/(k+1)
    return a,b-a*a,c*c/l,l*l*e*e/2
def kernel(L,t):
    f=np.cos(np.pi*np.fft.fftfreq(L))**(2*t)
    f[0]=0
    return np.fft.irfft(f[:L//2+1],L)
def cov(L,t,n,a):
    if t==np.inf:return 0.
    k=kernel(L,t)
    return np.cos(2*pi*n*np.arange(L)/L)@np.polynomial.polynomial.polyval(k,np.r_[0.,a[1:]])
L=64
a=weights(L,84)
A,V,b1,b2=poisson(8)
D=a[1]
print('A V b1 b2 projection',A,V,b1,b2,V-b1)
print('canonical A b1 b2 hidden slope',sqrt(a[0]),D,a[2],2*sqrt(D/8))
print('lag uniform cost, mode cost, uniform modulus, mode modulus, control modulus, pilot derivative, same-site gate derivative in reflected model')
V0=cov(L,0,0,a)
V1=cov(L,0,1,a)
def pred(t):
    u=V0-cov(L,t,0,a)
    v=V1-cov(L,t,1,a)
    gain=1-np.cos(pi/L)**(2*t)
    density=sqrt(8*D)*gain
    return u,v,.016-u,.016-v,.04-v,density,-v+2*D*gain
def first(func):
    lo=0
    hi=1
    while func(hi)>=0:lo,hi=hi,2*hi
    while hi-lo>1:
        k=(lo+hi)//2
        if func(k)<0:hi=k
        else:lo=k
    return hi
switch=first(lambda t:pred(t)[3])
for t in sorted({0,1,4,16,64,256,1024,4096,np.inf,switch-1,switch}):
    row=pred(t)
    print(t,*['%.11g'%x for x in row])
    assert row[2]>0 and row[4]>0 and ((t>=switch)==(row[3]<0))
assert V0<.005 and .029<V1<.030
print('density crossings 0.05..50')
for B in [.016,.04]:
    for uniform in (True,False):
        def gap(l):
            _,V,r,_=poisson(l)
            return B-V+uniform*r
        x=np.linspace(.05,50,500)
        print(B,uniform,*[round(brentq(gap,i,j),8) for i,j in zip(x,x[1:]) if gap(i)*gap(j)<0])
print('exploratory thresholds, q=2pi/L')
sc=(4*b2/(sqrt(2*pi)*b1))**(2/3)
reg=4*log(b1/(V-.016))
print('asymptotic coefficients',sc,reg)
print('L t(critical) scaled t(regular) scaled')
for l in (64,128,256,512,1024,2048,4096,8192,16384,32768):
    q=2*pi/l
    h=weights(l,84)
    # only powers through j=12 for lag >= 4, higher tail checked at bracket
    v=cov(l,0,1,h)
    def time(B):
        def slope(t):return B-v+cov(l,t,1,h[:13])
        k=first(slope)
        assert B-v+cov(l,k-1,1,h)>0>B-v+cov(l,k,1,h)
        return k
    x,y=time(V-b1),time(.016)
    print(l,x,'%.8g'%(x*q**(4/3)),y,'%.8g'%(y*q*q))
