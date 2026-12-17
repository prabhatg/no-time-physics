"""Near-elastic rescue from the occupied sqrt(2) shell. Exploratory."""
import numpy as np
from flint import arb as A,ctx
ctx.prec=160
c=A.pi()/16
K=23
V=np.arange(-K,K+1)
U=np.array(np.meshgrid(V,V,V,indexing='ij')).reshape(3,-1).T
def iz(v):return tuple(map(int,v))
p=np.array([1,0,0])
for r in [np.array(x) for x in [(1,1,0),(0,1,1),(-1,1,0)]]:
    q=U+r-p
    ok=(np.abs(q).max(axis=1)<=K)&((q*q).sum(axis=1)>1)&((U*U).sum(axis=1)>1)
    a=U[ok]
    b=q[ok]
    v=(np.sqrt(2)+np.linalg.norm(a,axis=1)-1-np.linalg.norm(b,axis=1))*float(c)
    print('sqrt2',iz(r),'hits',*[int((np.abs(v)<d).sum()) for d in [.001,.0001,2*np.pi/20000]])
    for cap in [4,8,16,23]:
        mask=np.maximum(np.abs(a).max(axis=1),np.abs(b).max(axis=1))<=cap
        j=np.argmin(np.where(mask,np.abs(v),np.inf))
        assert mask[j] and np.all(a[j]+r==b[j]+p)
        delta=c*(A(2).sqrt()+A(int(a[j]@a[j])).sqrt()-1-A(int(b[j]@b[j])).sqrt())
        assert abs(delta-v[j])<1.e-13
        print('cap, other input, other output, signed detuning',cap,iz(a[j]),iz(b[j]),delta.str(10))
# Interaction picture under H_int=g (exp(-i delta t) a_p* a_q* a_r a_s + h.c.).
from scipy.integrate import solve_ivp
delta=c*(A(2).sqrt()+A(68).sqrt()-1-A(75).sqrt())
assert 0<delta<A('.000034')
T=4160
print('window radians and sinc', (T*delta).str(9), ((T*delta/2).sin()/(T*delta/2)).str(9))
def checks(det,g):
    def evolve(t,a):
        p,q,r,s=a
        y=np.exp(-1j*det*t)
        return -1j*g*np.array([y*q.conjugate()*r*s,y*p.conjugate()*r*s,y.conjugate()*s.conjugate()*p*q,y.conjugate()*r.conjugate()*p*q])
    grid=np.linspace(0,T,200)
    def run(fun,a):
        res=solve_ivp(fun,(0,T),a,method='DOP853',t_eval=grid,rtol=3.e-14,atol=2.e-16,max_step=10.)
        assert res.success
        return res.y
    def oscillator(t,y):
        x,v=y
        return [v,-8*g*g*x*(1-x*x)-det*det*x]
    def from_sign(sign):
        a=run(evolve,[1,1,1,sign*1j])
        p,q,r,s=a
        x=abs(p)**2-1
        h=np.exp(-1j*det*grid)*p.conjugate()*q.conjugate()*r*s
        assert np.max(abs(2*g*h.real-det*x))<1.e-12
        assert np.max(abs(abs(a)**2-(1+np.outer([1,1,-1,-1],x))))<1.e-10
        y,v=run(oscillator,[0.,sign*2*g])
        assert np.max(abs(y-x))<1.e-9
        assert np.max(abs(v-2*g*h.imag))<1.e-11
        return x
    a=from_sign(1);b=from_sign(-1)
    assert max(abs(a+b))<1.e-10
    if det==0:assert abs(a[-1]-np.tanh(2*g*T))<1.e-9
    bound=4*g/(np.hypot(det,4*g)+abs(det)) if g else 0
    assert max(abs(a))<bound+1.e-10
    print('trial det g ceiling gains ±',*[f'{i:.8g}' if abs(i)>1.e-14 else 0 for i in [det,g,bound,a[-1],b[-1]]])
for det in [0,float(delta)]:
    for g in [0,1.e-6,1.e-4,1.e-3]:checks(det,g)
