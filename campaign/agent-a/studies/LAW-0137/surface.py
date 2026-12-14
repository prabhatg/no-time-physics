"""Two unreduced spin sums, modular regulator, independent integral and windings."""
import mpmath as mp
from scipy.integrate import quad
from scipy.special import k0
import numpy as np
import csv, math
mp.mp.dps=76
pi=mp.pi
def spin(t,M,a,b):
    # ratio of oscillator products with two Euclidean magnetic twists
    q=mp.exp(-pi*t)*(1j if M else 1)
    def th(n,z=0,d=0):
        return mp.jtheta(n,pi*z,q,d)*pi**d
    j,l,h=(2,3,4) if M else (4,2,3)
    C=th(j,0,2)/(4*th(j))-th(1,0,3)/(12*th(1,0,1))
    scale=2 if M else 1
    J=1/mp.mpf(3*scale**2)+t*t*C/pi**2
    eps=mp.mpf('1e-10')
    x,y=(1j*t*scale*mp.atan(eps*k)/pi for k in (a,b))
    D=th(j)**2*th(1,x)*th(1,y)
    raw=(th(l)**2*th(h,x)*th(h,y)-th(h)**2*th(l,x)*th(l,y))/D
    reduced=1+2*th(j,(x+y)/2)**2*th(1,(x-y)/2)**2/D
    assert abs(raw-reduced)<mp.mpf('1e-48')
    fourth=(eps**2*a*b*raw-eps**2*(a*a+b*b)/2)/(eps**4*scale**2)
    error=abs(fourth+J*(a*a-b*b)**2/2)
    assert error<mp.mpf('1e-8') and abs(J.imag)<mp.mpf('1e-65')
    return J.real,error
for t in map(mp.mpf,('.5','1','2','4')):
    for a,b in [(1,1),(1,2),(2,-1)]:
        j,e=spin(t,False,a,b)
        m,d=spin(t/4,True,a,b)
        odd=4*sum(k/mp.sinh(2*pi*k/t) for k in range(1,115,2))
        product=t*t/8*mp.jtheta(4,0,mp.exp(-pi*t/2))**4
        assert abs((j-4*m)-product)<mp.mpf('1e-60')
        assert abs(odd-product)<mp.mpf('1e-60')
        print(t,(a,b),'J37, JM, diff, max residual',
              *[mp.nstr(w,13) for w in (j,m,j-4*m,max(e,d))])

def theta4power(t):
    if t<2:
        q=math.exp(-2*math.pi/t)
        return 64/t**2*q*sum(q**(n*(n+1)) for n in range(6))**4
    q=math.exp(-math.pi*t/2)
    return (1+2*sum((-1)**n*q**(n*n) for n in range(1,9)))**4
def integral(r):
    f=lambda x:x*math.exp(-x)*theta4power(x/r)
    return np.sum([quad(f,a,b,epsabs=3e-14,epsrel=3e-14)
                   for a,b in [(0,2*r),(2*r,np.inf)]],axis=0)
def winding(r,N):
    coeff=np.zeros(N+1,dtype=np.int64)
    for j in range(1,N+1,2):
        coeff[j::j]+=j
    kernel=coeff[1:]*k0(2*np.sqrt(2*np.pi*r*np.arange(1,N+1)))
    return 128*r*r*np.sum(kernel[::2]),96*r*r*np.sum(kernel)

with open('threshold.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['r','H','quad_est','odd_winding','doubling_cut_change','R37','M_effective','total','via_R','doubled_over_original'])
    def total(r):return 2+4*integral(r)[0]
    last=6
    for r in [.01,.1,1,4,10]:
        N=math.ceil(62**2/(8*math.pi*r))
        H,err=integral(r)
        v,R=winding(r,N)
        v2,R2=winding(r,2*N)
        Rdouble=winding(2*r,N)[1]
        full=2+4*H
        via=2+(16*R-4*Rdouble)/3
        assert max(abs(v-H),abs(v-v2),abs(R-R2),abs(via-full))<1e-10
        assert 2<full<last
        last=full
        row=[r,H,err,v,abs(v-v2),R,full-2-8*R/3,full,via,total(4*r)/(16*full)]
        print('r H err winding refinement R37 M total via ratio',*row)
        w.writerow(['%.14g'%x for x in row])
