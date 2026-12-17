from quench import *
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
import numpy as np

def check(n,y):
    print('copies',n)
    E,P,_=spectrum(A(y))
    t=3*P/E
    w=n*E
    show('budget EFT cost w, min max impulse',n*A(y)**2/(16*pi**2),w,w*t,w*t.sqrt())
    # Bound radial speed and time on successive bins. Densities in units G^4.
    def potential(s):return (1-(R+s/200)**4)**2
    def h(s):return (s*(1+s/380)).tanh()
    low,high,pmin=A(0),A(0),A(1)
    for j in range(1000):
        l,r=A(j)/100,A(j+1)/100
        Klo=1-potential(l)-w*(h(r)**2+(1-h(r)**2)*t).sqrt()
        Khi=1-potential(r)-w*(h(l)+(1-h(l))*t)
        if Khi<0:
            show('necessarily stopped by L units, Kmax',r,Khi)
            return
        if not Klo>0:continue
        if Klo<pmin:pmin=Klo
        low+=L/(100*G**2*(2*Khi).sqrt())
        high+=L/(100*G**2*(2*Klo).sqrt())
    assert pmin>A('.001')
    # verify no bin skipped for every passing row
    for j in range(1000):
        l,r=A(j)/100,A(j+1)/100
        assert 1-potential(l)-w*(h(r)**2+(1-h(r)**2)*t).sqrt()>A('.001')
    show('min K, time low high, HTmax, rho(f) lower',pmin,low,high,high*H,w*h(A(10)))
    if n==42:
        width=A('1e-5')**2*A(y)*L/(8*pi)
        show('width, width/H, 1-survival upper, 90pct time in H',width,width/H,high*width,A(10).log()*H/width)
        # Arithmetic gate for the energy ceiling
        assert w>A('.9700') and w<A('.9701')
check(42,'.5')
check(43,'.5')
check(149,'.3')

a=float(A('.5')*L*T)
def mode(q,Z):
    # q=kτ, m0=0. Positive oscillator norm, negative-to-positive spin transition.
    e=np.hypot(a,q)
    def osc(t,s):return (s[1],-(q*q+(a*np.tanh(t))**2)*s[0])
    def mat(t):
        u=a*np.tanh(t)
        return np.array([[u,q],[q,-u]])
    x0=np.linalg.eigh(mat(-Z))[1][:,0].astype(complex)
    def spin(t,s):return -1j*mat(t)@s
    def sol(fun,y):
        out=solve_ivp(fun,(-Z,Z),y,method='DOP853',rtol=3e-11,atol=1e-13)
        assert out.success
        return out.y[:,-1]
    c,d=sol(osc,[1+0j,-1j*e])
    B=abs((c+d/(1j*e))/2)**2
    F=abs(np.linalg.eigh(mat(Z))[1][:,1]@sol(spin,x0))**2
    assert abs(B-(np.cosh(np.pi*np.sqrt(a*a-.25))/np.sinh(np.pi*e))**2)<1e-8
    assert abs(F-(np.sinh(np.pi*a)/np.sinh(np.pi*e))**2)<1e-8
    print('q Z B F',q,Z,'%.9g %.9g'%(B,F))
for q in [.1,1,3,5]:
    for Z in [14,18]:mode(q,Z)
# Alternative impulse kernel with rate selected by part of launch work
def impulse(rate,initial):
    a=float(A('.5')*L*T)/rate
    norm=42*(np.cosh(np.pi*np.sqrt(a*a-.25))**2+np.sinh(np.pi*a)**2)/(np.pi**2*(float(T*G)/rate)**4)
    def func(q):return norm*q*q*(q if initial else np.hypot(q,a))/np.sinh(np.pi*np.hypot(q,a))**2
    return quad(func,0,80,epsabs=1e-11,epsrel=1e-11)[0]
for s in [0,.1,.25,.5,1.]:
    rate=brentq(lambda r:r*r+s*impulse(r,True)/(1-float(V))-1,.5,1.)
    print('used recoil, rate, impulse cost, final budget',s,*['%.10g'%x for x in [rate,impulse(rate,True),impulse(rate,False)]])
